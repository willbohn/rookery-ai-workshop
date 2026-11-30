#!/usr/bin/env python3
"""Compare sequential quest progression before and after a configuration change."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union


QuestId = Union[str, int]
Counts = Dict[str, int]


@dataclass(frozen=True)
class Quest:
    id: QuestId
    title: str
    cost: Counts
    grant: Counts


@dataclass(frozen=True)
class Configuration:
    starting_energy: int
    quests: List[Quest]


@dataclass(frozen=True)
class Shortfall:
    resource: str
    required: int
    available: int

    def describe(self) -> str:
        return f"{self.resource}: required {self.required}, available {self.available}"


@dataclass(frozen=True)
class Result:
    completed: int
    blocked: Optional[Quest]
    shortfalls: Tuple[Shortfall, ...]

    def describe(self, total: int) -> str:
        progress = f"completed {self.completed}/{total}"
        if self.blocked is None:
            return progress
        details = "; ".join(shortfall.describe() for shortfall in self.shortfalls)
        return f"{progress}; blocked at {self.blocked.title} [{self.blocked.id}] ({details})"


def count(value: object, location: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{location} must be a nonnegative integer")
    return value


def counts(value: object, location: str) -> Counts:
    if not isinstance(value, dict):
        raise ValueError(f"{location} must be an object of item counts")
    return {
        resource: count(quantity, f"{location}[{resource!r}]")
        for resource, quantity in value.items()
    }


def read_configuration(path: Path) -> Configuration:
    try:
        with path.open(encoding="utf-8") as stream:
            data = json.load(stream)
        if not isinstance(data, dict):
            raise ValueError("configuration must be an object")
        energy = count(data.get("starting_energy"), "starting_energy")
        entries = data.get("quests")
        if not isinstance(entries, list):
            raise ValueError("quests must be an array")

        quests: List[Quest] = []
        seen = set()
        for index, entry in enumerate(entries):
            location = f"quests[{index}]"
            if not isinstance(entry, dict):
                raise ValueError(f"{location} must be an object")
            quest_id = entry.get("id")
            if type(quest_id) not in (str, int) or quest_id == "":
                raise ValueError(f"{location}.id must be a nonempty string or an integer")
            if quest_id in seen:
                raise ValueError(f"{location}.id repeats quest ID {quest_id!r}")
            seen.add(quest_id)
            title = entry.get("title")
            if not isinstance(title, str):
                raise ValueError(f"{location}.title must be a string")
            quests.append(
                Quest(
                    quest_id,
                    title,
                    counts(entry.get("cost"), f"{location}.cost"),
                    counts(entry.get("grant"), f"{location}.grant"),
                )
            )
        return Configuration(energy, quests)
    except (OSError, ValueError) as error:
        raise ValueError(f"{path}: {error}") from error


def simulate(config: Configuration, starting_incubators: int) -> Result:
    inventory = {"energy": config.starting_energy, "incubator": starting_incubators}
    for index, quest in enumerate(config.quests):
        shortfalls = tuple(
            Shortfall(resource, required, inventory.get(resource, 0))
            for resource, required in sorted(quest.cost.items())
            if inventory.get(resource, 0) < required
        )
        if shortfalls:
            return Result(index, quest, shortfalls)
        for resource, required in quest.cost.items():
            inventory[resource] = inventory.get(resource, 0) - required
        for resource, quantity in quest.grant.items():
            inventory[resource] = inventory.get(resource, 0) + quantity
    return Result(len(config.quests), None, ())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()

    try:
        before = read_configuration(args.before)
        after = read_configuration(args.after)
        if [quest.id for quest in before.quests] != [quest.id for quest in after.quests]:
            raise ValueError("before and after must have identical ordered quest ID sequences")
    except ValueError as error:
        parser.error(str(error))

    total = len(before.quests)
    for incubators in (0, 1):
        original = simulate(before, incubators)
        updated = simulate(after, incubators)
        print(f"Starting incubators: {incubators}")
        print(f"  Before: {original.describe(total)}")
        print(f"  After:  {updated.describe(total)}")
        quest = updated.blocked
        if quest is not None and updated.completed < original.completed:
            details = "; ".join(shortfall.describe() for shortfall in updated.shortfalls)
            print(f"  First newly blocked: {quest.title} [{quest.id}] ({details})")
        else:
            print("  First newly blocked: none")


if __name__ == "__main__":
    main()