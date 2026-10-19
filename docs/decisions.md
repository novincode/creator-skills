# Decision log

Short records of choices that shape the repo. Newest at the bottom. Format: context, decision, consequence.

## D-001 · Use the open Agent Skills format, don't invent one
**Context.** Claude Code, Codex, Cursor, Gemini CLI, Copilot and others read `SKILL.md` folders.
**Decision.** Every skill follows the [agentskills.io spec](https://agentskills.io/specification). Pack-specific data goes in `metadata`.
**Consequence.** Works across agents. We can't use features one agent has and others don't, unless they degrade gracefully.

## D-002 · Flat `skills/` folder, categories in metadata
**Context.** Category folders (`skills/writing/hook-craft`) look tidy but lengthen install paths, and installers flatten them anyway.
**Decision.** `skills/<name>/`, flat. `metadata.category` + the README group them.
**Consequence.** Names must be unique and descriptive on their own.

## D-003 · No `creator-` prefix on skill names
**Context.** Prefixes avoid collisions but make every name longer and noisier, and Claude plugins already namespace skills (`creator:hook-craft`).
**Decision.** Descriptive names that are unlikely to collide (`hook-craft`, not `hooks`, which would clash with agent "hooks").
**Consequence.** Review new names for collisions with popular packs.

## D-004 · Taste lives in the user's `.creator/` folder
**Context.** The original ask: "train it on what I like". Fine-tuning isn't portable. Hardcoding one person's taste ruins the pack for everyone else.
**Decision.** Skills read `.creator/profile.md`, `taste.md`, `bible.md`, `kill-list.txt`. Calibration rounds write verdicts into `taste.md`.
**Consequence.** The same pack serves a family-friendly science channel and a foul-mouthed history channel. Taste is inspectable and editable.

## D-005 · Dev-only content stays outside skill folders
**Context.** Evals, the evidence bank and calibration rounds are big and useless at runtime.
**Decision.** They live at the repo root and are never referenced by path from a skill.
**Consequence.** Installs stay small. Knowledge reaches users only through promotion into `references/`.

## D-006 · Evidence grades on every claim
**Context.** Creator advice is full of confident lore. "Science of storytelling" means separating what's measured from what's repeated.
**Decision.** `[A]`–`[D]` grades (architecture §6). Promotion from bank → pattern → reference.
**Consequence.** Slower to add claims. More trustworthy when we do.

## D-007 · No npm package or CLI in v0.x
**Context.** `npx skills add novincode/creator-skills` already installs to ~40 agents, and `/plugin marketplace add` covers Claude Code.
**Decision.** Ship skills only. Revisit when there is stateful tooling worth distributing.
**Consequence.** Zero install code to maintain.

## D-008 · Store analysis, never scripts
**Context.** The ask was to "copy the most successful scripts". Republishing creators' scripts is copyright infringement and also teaches the wrong thing (copying words instead of mechanisms).
**Decision.** The bank stores beat maps, timestamps, mechanism tags, and short quotes (≤ 25 words, ≤ 2 per teardown). Raw transcripts stay local in `bank/_raw/` (gitignored).
**Consequence.** Legal to publish. Forces us to extract the *why*.

## D-009 · Maintainer skills are internal
**Context.** `npx skills add` scans `.claude/skills/` too.
**Decision.** Maintainer skills set `metadata.internal: true`.
**Consequence.** Users don't get repo-maintenance skills installed by accident.

## D-010 · Router + specialists, not a monolith
**Context.** One mega-skill is easy to start and impossible to test. A swarm of micro-skills confuses selection.
**Decision.** `creator` routes and runs the pipeline. 16 specialists each own one job.
**Consequence.** Each specialist can be evaluated and improved alone.
