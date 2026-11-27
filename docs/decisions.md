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
**Decision.** `creator` routes and runs the pipeline. Specialists each own one job (16 at v0.1, 19 at v0.2).
**Consequence.** Each specialist can be evaluated and improved alone.

## D-011 · A depth dial instead of one fixed context size
**Context.** Visual and sound craft has far more depth than one SKILL.md can hold, and the user wants it to cost only what the task needs ("5k or 10k, or ask how deep to go").
**Decision.** Four depths (`lean`, `auto`, `standard`, `deep`), default `auto`. References list their size and depth. Architecture §4.
**Consequence.** The same skill serves a one-line fix and a full brand system. References must stay one topic each so `auto` can pick precisely.

## D-012 · Batch looking, capped crit passes
**Context.** Agents that can render tend to screenshot after every change, burning context and time. GPT's BrainKit got one thing right: never claim a result you didn't inspect.
**Decision.** Inspect, but in batches: one contact sheet of key frames per pass, one crit and one fix pass by default.
**Consequence.** Reviews are honest and cheap. Hosts that render frames in one call (contact sheets, frame grids) are preferred.

## D-013 · Taste = craft floor + school + dials
**Context.** "Make it good" means different things to a Swiss-poster designer and a Gen-Z TikTok editor, and both are right in their school.
**Decision.** Separate the non-negotiable craft floor from schools (accepted aesthetic families) and dials (continuous settings). Architecture §8.5.
**Consequence.** The pack can produce many accepted tastes without averaging them into beige. User verdicts move dials or schools instead of piling up vague notes.

## D-014 · `art-direction`, `typography` and `illustration` become skills
**Context.** The old `motion-design`, `color-design` and `sound-design` skills were short alpha sketches. Deciding *what to show* (concept → elements → style), choosing type, and drawing were not owned by anyone.
**Decision.** Add `art-direction` (the look: concept, school, composition, texture, compositing, crit), `typography` (type choice, layout, captions) and `illustration` (drawing and character design that doesn't read as AI). Rebuild motion, color and sound with references and tools.
**Consequence.** 20 skills. Production order gains a Look step (architecture §2) before the craft specialists.
