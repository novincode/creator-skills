# Changelog

All notable changes to this pack. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/); while in 0.x, minor versions may include breaking changes, always listed under **Breaking**.

## [Unreleased]

### Added

- Add a beginner contribution guide and an issue template for sharing experiments.

### Fixed

- Clarify the vertical safe-zone guidance in Art Direction so the skill docs pass the existing prose check.

## [0.3.0] - 2026-11-28

Lessons from a test production where two agents each used two skill packs to animate the same 6-line script (four films). Each lesson went to the skill that owns it.

### Added
- `sound-design/references/film-scoring.md`: harmony by feeling, notes tied to objects on screen, silence as a note, depth as pitch, how samplers and pitch-shift limits work, building notes from generated tones, with "Candles" as a worked example.
- `sound-design`: floor rules "Can't hear it? Measure it and say so" and "Level-match before any comparison"; `mix.md` gains ffmpeg checks for loudness, peaks, silence and level-matching.
- `creator`: the direction loop (first look → one written note, logged verbatim → V2), "keep the spec or flag the break", and "log model and effort from the app, never from memory".
- `art-direction/references/crit.md`: "Contact sheets can lie" (flatten cut-outs onto mid-grey, size the grid to the image count, build one image at a time) and a 100% crop at the peak of every zoom.
- `motion-design/references/cheap-tells.md` #23: soft layers clipped at their bounds mid-zoom, with the padding fix.
- `illustration`: pose-set check against the prompt list before rigging (scale drift, wrong emotion, mirrored pairs).
- `visual-prompting`: "never upscale to fill" floor rule; GPT Image card notes outputs arriving below the asked size.
- `evals/sound-design.md`: case 06, scoring a short from generated tones.

### Changed
- `sound-design`: one musical idea, not a medley; pull SFX beds when the music carries the feeling; measure the pitch of generated tones before using them as notes. Description now covers composing scores.
- `voice-direction`: level-match every take before auditions; an agent that can't hear says so and hands over 2–3 matched takes. Audition protocol gains a level-match step.
- `typography/references/captions.md`: one caption band with clean hand-offs, overlaps checked numerically at every boundary.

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
