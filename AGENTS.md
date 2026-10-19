# AGENTS.md

Instructions for any AI agent (Claude, Codex, Gemini, Cursor, anything) working **on** this repository. If you're here to *use* the skills to make content, you want `skills/creator/SKILL.md` instead.

## What this repo is

An open-source pack of [Agent Skills](https://agentskills.io/specification) that turns an AI into a creator's team: storyteller, hook writer, scriptwriter, storyboard artist, voice director, art director, and the researcher who studies what actually goes viral.

Read [docs/architecture.md](docs/architecture.md) before changing structure. It is the contract.

## Map

| Path | What | Shipped to users? |
|---|---|---|
| `skills/` | The skills. Flat. One folder per skill. | Yes |
| `bank/` | Evidence: teardowns of real videos, creator studies, patterns | No |
| `calibration/` | Taste rounds: script variants + the user's verdicts | No |
| `evals/` | Test cases and results per skill | No |
| `.claude/skills/` | Maintainer skills (internal) | No |
| `scripts/` | Repo tooling | No |
| `docs/` | Architecture, authoring standard, decisions, install | No |

## Roles

Pick the role that matches the task and load its maintainer skill:

| Task | Role | Load |
|---|---|---|
| Study a video or creator, add evidence | Researcher | `.claude/skills/bank-researcher/SKILL.md` |
| Add or change a skill | Skill author | `.claude/skills/skill-author/SKILL.md` |
| Test whether a skill actually helps | Evaluator | `.claude/skills/skill-evaluator/SKILL.md` |
| Update model docs (ElevenLabs, image, video, music) | Refresher | `.claude/skills/docs-refresher/SKILL.md` |

## Hard rules

1. **Run the validator before every commit:** `python3 scripts/validate_skills.py`. It must pass.
2. **No links out of a skill folder.** Mention other skills by name, never by path.
3. **Grade every claim** in references: `[A]` measured, `[B]` our bank, `[C]` practitioner lore, `[D]` hypothesis. Never present C or D as science.
4. **No copyrighted scripts in the repo.** Analysis, beat maps, timestamps and quotes of ≤ 25 words only. Raw transcripts go in `bank/_raw/` (gitignored).
5. **No invented facts in examples.** Example scripts about real events must be checkable; list sources at the top of the file.
6. **Taste is data.** Never hardcode one creator's preferences into a skill. Put them in a `.creator/` template default or a calibration verdict.
7. **Model-specific advice needs a date.** Anything about a named AI model carries `verified: YYYY-MM-DD` and source URLs.
8. **Write the way the skills tell users to write.** Plain words. Run `python3 skills/human-writing/scripts/slop_check.py` on any prose you add to `skills/`.

## Commits

Conventional commits: `feat(hook-craft): ...`, `fix(validator): ...`, `docs: ...`, `research(bank): ...`, `eval(story-craft): ...`. One skill per commit when you can. Update `CHANGELOG.md` under `Unreleased`.
