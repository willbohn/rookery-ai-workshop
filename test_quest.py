"""Behavior checks for the public workshop fixtures and comparison contract."""
from pathlib import Path
import subprocess
import sys
import unittest
from quest import Configuration, Quest, count, read_configuration, simulate

class Progression(unittest.TestCase):
    def test_original(self) -> None:
        for n in (0,1): self.assertEqual(simulate(read_configuration(Path('cases/original.json')),n).completed,5)

    def test_reward_move(self) -> None:
        c=read_configuration(Path('cases/moved.json'))
        r=simulate(c,0)
        self.assertEqual((r.completed,r.shortfalls[0].describe()),(3,'incubator: required 1, available 0'))
        self.assertEqual(simulate(c,1).completed,5)

    def test_energy(self) -> None:
        for n in (0,1):
            r=simulate(read_configuration(Path('cases/tired.json')),n)
            self.assertEqual((r.completed,r.shortfalls[0].resource),(1,'energy'))

    def test_cannot_spend_own_reward(self) -> None:
        c=Configuration(0,[Quest('x','X',{'stone':1},{'stone':1})]); self.assertEqual(simulate(c,0).completed,0)

    def test_invalid_counts(self) -> None:
        for x in (-1,True,1.5):
            with self.assertRaises(ValueError): count(x,'cost')

    def test_identity(self) -> None:
        p='cases/original.json'; out=subprocess.check_output([sys.executable,'quest.py',p,p],text=True)
        self.assertEqual(out.count('First newly blocked: none'),2)

    def test_saved_comparisons(self) -> None:
        for case in ('original', 'moved', 'tired'):
            with self.subTest(case=case):
                output = subprocess.check_output(
                    [sys.executable, 'quest.py', 'cases/original.json', f'cases/{case}.json'],
                    text=True,
                )
                self.assertEqual(output, Path(f'evidence/{case}.txt').read_text(encoding='utf-8'))

    def test_readme_example(self) -> None:
        example = Path('evidence/moved.txt').read_text(encoding='utf-8')
        self.assertIn(f'```text\n{example}```', Path('README.md').read_text(encoding='utf-8'))
