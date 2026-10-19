# Changelog

All notable changes to this pack. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/); while in 0.x, minor versions may include breaking changes, always listed under **Breaking**.

## [Unreleased]

## [0.1.0] - 2026-10-19

### Added
- 17 skills: `creator` (router); writing: `human-writing`, `story-craft`, `hook-craft`, `script-writing`, `comedy-writing`, `creative-ideation`, `packaging`; production: `storyboarding`, `voice-direction`, `visual-prompting`, `motion-design`, `color-design`, `sound-design`; `series-bible`, `content-research`, `prompt-engineering`.
- `.creator/` user layer: profile, taste log and series bible templates; dials for profanity (0–3), energy, humor, formality, reading grade.
- Production format v1 for scripts (shared by script, storyboard, voice and sound skills).
- `slop_check.py`: machine-writing tell checker with user kill lists and ignore markers.
- `yt_fetch.py`: metadata, deduped transcript, "most replayed" peaks and outlier score for teardowns.
- ElevenLabs model card verified 2026-10-19 (Eleven v4, v4 Turbo, v3, Multilingual v2, Flash).
- Evidence bank: schemas, grades, copyright policy, creator watchlist.
- Calibration round 01 (eight variants of one true story, two v4 voice markups).
- Eval cases for `human-writing`, `hook-craft`, `story-craft`, `script-writing`, `voice-direction`.
- Maintainer skills (internal): `bank-researcher`, `skill-author`, `skill-evaluator`, `docs-refresher`.
- Validator, CI workflow, issue and PR templates, funding links.
