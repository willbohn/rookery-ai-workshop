# Changelog

## Unreleased
### Added
- Checks for missing slide images, differences between gameplay and the checker, and invalid rule files. Failed browser checks now save diagnostics.
- GitHub Actions checks for the quest rules, saved results, and both offline HTML downloads.
- A live CI badge, local link and citation checks, weekly CI runs, and weekly dependency update checks.
- A citation for the playable workshop snapshot and its creator.
- Opening objective, field badge on completion, and a confirmed restart from either intentional dead end. The talk uses fresh captures of the finished game.
- Canonical standalone HTML talk with embedded gameplay films, terminal captures and optional playable checkpoints. The PDF and PowerPoint are fallback copies.
- Quest progression checker, replay captures, offline deck and Q&A.
- Playable offline Lantern Shoals expedition with original artwork, six UI replays and a rebuilt screenshot-led deck.

### Changed
- The README now pairs the two players’ quest 4 screenshots with steps to reproduce both outcomes and the full checker output.

### Fixed
- Keyboard focus now follows the selected island to its action. Escape returns from the embedded game to the slide. CI checks keyboard navigation and layout.
