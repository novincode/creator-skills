# Changelog

All notable changes to this pack. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/); while in 0.x, minor versions may include breaking changes, always listed under **Breaking**.

## [Unreleased]

## [0.2.0] - 2026-11-27

### Added
- `art-direction` skill: concept → device → elements, a library of ~25 style schools with full recipes, taste dials, a feelings→pro-terms vocabulary, composition, finish (texture, light, compositing), one-pass crit, where to find references.
- `typography` skill: fonts by voice with open-license alternatives to overused defaults, scales and spacing, captions and safe zones.
- `illustration` skill: gesture, construction, shape language, line weight, eyes and expressions, weight and hands, rig-ready characters, not-AI review.
- `palette_check.py` (color-design): OKLCH, WCAG and APCA contrast, value groups and collisions, chroma budget, even-lightness ramps.
- `motion_calc.py` (motion-design): ms↔frames, per-frame bezier baking, spring overshoot/settle, front-loaded stagger, decaying camera shake.
- `packaging/references/metadata.md`: titles, descriptions, chapters, tags and Shorts captions that rank without reading as AI.
- Depth dial (`lean` / `auto` / `standard` / `deep`) and look budget (batch review, one crit, one fix pass): architecture §4, D-011, D-012.
- Taste model (craft floor + school + dials): architecture §8.5, D-013. Profile template gains `depth`, `school` and `dials`.
- Eval cases for `art-direction`, `motion-design`, `color-design`, `typography`, `illustration`, `sound-design`.

### Changed
- `motion-design`, `color-design`, `sound-design` rebuilt from alpha sketches into beta skills with references: principles with numbers, timing and easing, transitions, kinetic type, impacts, cheap tells; color theory, palettes, scripts and grading; spotting, clichés, mix, AI SFX prompting, music.
- `creator` routes to the new skills and runs a Look step before production.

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
