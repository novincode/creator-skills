# Architecture

> Skills are verbs. References are nouns. Taste is data. Evidence earns its way in.

This document is the contract for how the repo is built. If a change breaks a rule here, change this document first, in the same PR, with a reason in [decisions.md](decisions.md).

---

## 1. The layers

```
┌──────────────────────────────────────────────────────────────────────┐
│  SHIPPED  (what users install)                                        │
│                                                                        │
│  skills/<name>/SKILL.md        procedure + hard rules   (loaded on use) │
│  skills/<name>/references/     craft knowledge          (loaded on need)│
│  skills/<name>/scripts/        deterministic tools      (run, not read) │
│  skills/<name>/assets/         templates, word lists    (copied/used)   │
├──────────────────────────────────────────────────────────────────────┤
│  USER-OWNED  (lives in the user's project, never in this repo)        │
│                                                                        │
│  .creator/profile.md   who they are, audience, voice dials             │
│  .creator/taste.md     verdicts: liked / hated + why  (highest weight)  │
│  .creator/bible.md     series bible: format, look, sound, voice IDs     │
│  .creator/kill-list.txt  their own banned words (extends the default)   │
├──────────────────────────────────────────────────────────────────────┤
│  DEV-ONLY  (in this repo, never shipped)                               │
│                                                                        │
│  bank/          evidence: teardowns, creator studies, patterns          │
│  calibration/   taste rounds: variants + verdicts                       │
│  evals/         test cases + baseline-vs-skill results                  │
│  .claude/skills maintainer skills: researcher, author, evaluator        │
│  scripts/       repo tooling (validator)                                │
└──────────────────────────────────────────────────────────────────────┘
```

Why three layers:

- **Shipped** stays small and self-contained so it works in any agent that reads the [Agent Skills](https://agentskills.io/specification) format.
- **User-owned** keeps the skills generic. One creator's taste never gets hardcoded into the pack. The same skill writes clean and corporate for one user and foul-mouthed and fast for another, because it reads `.creator/`.
- **Dev-only** is where the science happens. The bank can grow to thousands of teardowns without costing a single token at runtime. Knowledge moves from the bank into `references/` only through promotion (§6).

## 2. The pipeline

Every skill does one job a human specialist does. They chain through named artifacts with fixed shapes, so any skill can pick up another's output.

| # | Stage | Skill | Takes | Produces | Gate (must pass to move on) |
|---|-------|-------|-------|----------|-----------------------------|
| 0 | Brief | `creator` | request + `.creator/` | **Brief** | One-sentence premise + who it's for + length + platform |
| 1 | Ideas | `creative-ideation` | Brief | **Angle list** | ≥ 15 angles, obvious ones named and killed |
| 2 | Package | `packaging` | Angle list | **Package** (title, thumbnail, first frame, promise) | "Would a stranger click?" + "Can we deliver it?" |
| 3 | Story | `story-craft` | Package | **Beat sheet** | Every beat turns something; linked by *but/therefore* |
| 4 | Hook | `hook-craft` | Beat sheet + Package | **Hook set** | Opens a loop the video closes; matches the package |
| 5 | Script | `script-writing` + `human-writing` | Beat sheet + Hook | **Script** (production format) | Fits runtime; `slop_check` clean; read-aloud pass |
| 6 | Storyboard | `storyboarding` | Script | **Storyboard table** | Every shot has an intent; no filler B-roll |
| 6.5 | Look | `art-direction` | Script + Storyboard + Bible | **Look sheet** (concept, school, dials, palette roles, type, motion language, texture, sound palette) | Every element traces to the story; the obvious version named and beaten |
| 7 | Production | `motion-design`, `color-design`, `typography`, `illustration`, `sound-design`, `voice-direction`, `visual-prompting` | Look sheet + Script + Storyboard | **Motion spec, palette, type spec, character sheet, cue sheet, VO pack, prompt pack** | Matches the look sheet; one contact-sheet crit passed; model docs fresh |
| 8 | Consistency | `series-bible` | Everything | **Bible diff** | No unapproved drift |

Support skills sit outside the line: `comedy-writing` (jokes anywhere), `prompt-engineering` (prompts for any AI), `content-research` (teardowns that feed the bank).

The router (`creator`) does not force the whole line. "Write me a hook" goes straight to `hook-craft`. The line exists so that when someone says "make me a video", nothing gets skipped.

The artifact shapes are defined where they are produced (for example, the Script format lives in `script-writing/references/production-format.md`). A consumer skill carries a short summary of the shape it expects, so it still works when installed alone.

## 3. Why job-shaped skills, not 1 and not 100

- **One giant skill** loads everything, triggers on everything, and can't be tested in pieces.
- **A hundred tiny skills** crowd the startup context (every description costs ~100 tokens, every session) and the model starts picking the wrong one.
- **Job-shaped skills**: each one maps to a person you'd hire (story editor, hook writer, voice director, colorist). Each has one clear trigger and can be evaluated on its own.

**Rule for adding a skill.** A new skill needs all three:
1. A distinct job with its own trigger phrase ("storyboard this", "direct the voiceover").
2. Knowledge that other skills don't need, too big for a reference file elsewhere (roughly 150+ lines).
3. At least five eval cases in `evals/`.

Otherwise it's a reference file inside an existing skill.

## 4. Context budget

| Thing | Budget | Enforced by |
|---|---|---|
| `description` | ≤ 1024 chars; aim for ≤ 400 | validator |
| `SKILL.md` body | target ≤ 300 lines, hard cap 500 | validator (warn / fail) |
| One reference file | one topic, aim for ≤ 250 lines | review |
| Reference depth | one level: SKILL.md → reference. A reference never requires another reference. | review |
| Bank | never loaded whole; grep / search by tag | `content-research` procedure |

SKILL.md holds the *procedure* and the *floor* (rules that must apply even if no reference is read). References hold depth that's only needed sometimes.

### Depth dial (D-011)

Every production skill runs at one of four depths. The user can set it per request ("go deep on color") or in `.creator/profile.md` (`depth:`). Default is `auto`.

| Depth | Loads | Rough cost | Use for |
|---|---|---|---|
| `lean` | SKILL.md only | 2–4k tokens per skill | Quick fixes, one element, tight budgets |
| `auto` (default) | SKILL.md + only the references the task touches (usually 0–2) | 4–8k | Almost everything |
| `standard` | SKILL.md + the core references listed for a full piece | 8–12k | A full video or a brand system |
| `deep` | Everything relevant, plus a written rationale per decision | 12–25k | Hero pieces, style guides, teaching |

Each SKILL.md's references table states the approximate size of each file and which depth loads it. A skill never loads a reference "just in case".

### Look budget (D-012)

Checking work costs tokens too. Visual and audio review follows one rule: **batch, then judge once.**

- Render or capture the key frames of a piece *together* (a contact sheet: 6–12 frames at the moments that matter, one call) and critique them in one pass.
- Default: one crit pass and one fix pass. A third pass only if the user asks or a floor rule still fails.
- Never screenshot after every small change. Change in batches, look in batches.
- When the host can't render, say so and list what a render must verify. Don't pretend you saw it.


## 5. Cross-skill links

- Skills mention each other **by name only** ("hand the beat sheet to `hook-craft`"), never by file path. Paths break when someone installs one skill alone.
- Relative links inside a skill must stay inside that skill's folder. The validator fails a link that climbs out.
- Every skill that writes words carries the 8-line voice floor from `human-writing` inline. Duplication of eight lines is cheaper than a broken dependency.

## 6. Evidence and promotion

Every claim in a reference carries a grade:

| Grade | Means | Example |
|---|---|---|
| **[A]** | Measured: peer-reviewed research, or data published by the platform | Information-gap theory of curiosity (Loewenstein, 1994) |
| **[B]** | Seen in ≥ 3 teardowns across ≥ 2 creators in our bank | (earned through `bank/`) |
| **[C]** | Practitioner consensus: widely taught by working creators, not measured | "Change the visual every few seconds in Shorts" |
| **[D]** | Hypothesis: plausible, untested | anything new |

Promotion path: **teardown → pattern → reference**.
1. A teardown in `bank/teardowns/` tags the moves it sees.
2. When a move shows up in ≥ 3 teardowns from ≥ 2 creators, a pattern file is written in `bank/patterns/` linking the evidence.
3. The pattern is then allowed into a skill's `references/` as a **[B]** claim, citing the pattern id.

Demotion: when evals or new teardowns contradict a claim, downgrade it and note why. Being wrong in public is fine. Being wrong forever isn't.

Copyright: the bank stores **analysis**, not scripts. See [bank/README.md](../bank/README.md#copyright).

## 7. Freshness

AI models change monthly. Every model card (voice, image, video, music) carries:

```
verified: 2026-10-19
sources: [official docs URLs]
```

Skills treat a card older than **60 days** as stale and must refresh it from official docs before relying on anything version-specific. The `docs-refresher` maintainer skill does this for the repo.

## 8. Profile resolution

When two sources disagree, the higher one wins:

1. What the user says in the current message
2. `.creator/taste.md` (verdicts from real reactions)
3. `.creator/bible.md` (for series work)
4. `.creator/profile.md` in the project
5. `~/.creator/profile.md` (global)
6. Skill defaults

Taste beats profile because it's what the user actually reacted to, not what they think they like.

## 8.5 The taste model (D-013)

"Good" is not one look. It's a coherent choice, executed with craft. Taste is split into three parts so it can be named, varied and learned:

1. **Craft floor.** Not taste. Applies to every school: value structure, readable type, purposeful motion, clean sync, no unmotivated effects. Lives in each skill's floor.
2. **School.** A coherent family of choices that a community of working designers accepts as good (Swiss editorial, cinematic documentary, handmade/collage, playful cartoon, maximalist pop, luxury minimal and so on). Lives in `art-direction` references. A piece picks one school, or a declared blend of two.
3. **Dials.** Continuous settings inside a school: density, finish, energy, temperature, realism, humor, era. Set per project in the look sheet and remembered in `.creator/taste.md`.

A verdict from the user ("too clean", "this feels cheap") becomes a dial change or a school change, written down with the reason.

## 9. Versioning

- **Pack**: SemVer in `.claude-plugin/marketplace.json` `metadata.version`, logged in `CHANGELOG.md`.
- **Skill**: `metadata.version` and `metadata.status` in frontmatter.
  - `alpha`: works, thin knowledge, no evals yet
  - `beta`: full procedure, references graded, eval cases exist
  - `stable`: evals show it beats baseline; used on real published content
- **Breaking change** = changing an artifact shape (§2), a dial name or range, or a `.creator/` file format. Requires a major bump of the pack before 1.0's guarantees apply, a minor bump while in 0.x, and a migration note.

## 10. What we deliberately don't build (yet)

| Thing | Why not now | Revisit when |
|---|---|---|
| npm package / custom CLI | `npx skills add` and the Claude plugin marketplace already install to ~40 agents. A CLI is another thing to maintain. | We ship stateful tooling (profile wizard, bank search) that needs distribution |
| MCP server | Grep over markdown is enough for a bank under ~500 teardowns | Bank search needs ranking, or we wire generation APIs (ElevenLabs, image, video) into one tool |
| Scrapers | Legal and maintenance cost | Never as a shipped feature. Research uses the official API for metadata and local caption fetching for analysis (see `content-research`) |
| Fine-tuning | Taste lives in `.creator/taste.md`, which is cheaper, inspectable and portable across models | Never, for this repo |

## 11. Lessons taken from other skill projects

- **anthropics/skills**: the format spec moved out of the content repo into its own standard (agentskills.io); the marketplace groups skills into installable plugins with `"source": "./"` and `"strict": false`. *We follow both: we don't define our own format, and we ship as one marketplace plugin.*
- **obra/superpowers**: a description should say *when* to use the skill, not summarize *how*. If it summarizes the workflow, the model follows the summary and skips the body. Skills there are tested by running agents through pressure scenarios. *We copy both habits: trigger-first descriptions, and evals that run the skill against a no-skill baseline.*
- **vercel-labs/skills**: scans `skills/` and agent folders up to three levels, supports `metadata.internal: true` to hide maintainer skills. *Our maintainer skills under `.claude/skills/` are marked internal so `npx skills add` doesn't install them on users.*
- **Flat beats nested.** Category folders look organized but break short install paths and make names collide. We keep `skills/` flat and put categories in metadata and the README.
