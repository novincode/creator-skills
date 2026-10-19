# Authoring standard

How to write a skill for this pack. The validator (`scripts/validate_skills.py`) enforces the parts marked **(enforced)**.

## Folder

```
skills/<name>/
├── SKILL.md            required
├── references/         optional: depth, loaded on need
├── scripts/            optional: deterministic tools (stdlib only, no installs)
└── assets/             optional: templates, word lists, schemas
```

- `<name>`: lowercase, digits, single hyphens, ≤ 64 chars, equals the folder name. **(enforced)**
- Flat. No category folders. Category goes in `metadata.category`.

## Frontmatter

```yaml
---
name: hook-craft
description: Writes the first seconds of a video ... Use when the user asks for a hook, an intro, a cold open ...
license: MIT
metadata:
  version: "0.1.0"
  status: beta            # alpha | beta | stable   (enforced)
  category: writing       # router | writing | production | consistency | research | meta   (enforced)
  pack: creator-skills
---
```

## The description is a trigger, not a summary

The description decides whether the skill loads at all. Write it in two parts:

1. **What it makes**, in one clause, third person.
2. **When to use it**: the phrases a user would actually type, plus symptoms ("sounds like AI", "nobody watches past 5 seconds").

Do **not** describe the workflow in the description. If the description says "first brainstorm, then score, then pick", the model may follow that and never read the body.

≤ 1024 chars **(enforced)**. Aim for under 400.

## The body

Order:

1. **One-paragraph job statement.** What good looks like.
2. **The floor.** Rules that apply every time, even if no reference is read.
3. **Procedure.** Numbered steps. Each step produces something.
4. **Output shape.** Exactly what the skill returns.
5. **References table.** Which file to read for what. One level deep.

Budgets: target ≤ 300 lines, hard cap 500. **(enforced: warn at 300, fail at 500)**

## Writing rules for skill text

- Write instructions as you'd brief a sharp new hire. Imperative, specific, short.
- Give the reason behind a rule when the reason changes behavior. "Spell out numbers, because TTS models misread digits" is better than "Spell out numbers".
- Prefer positive instructions ("use short words") with the failure named once ("not 'utilize'"). Long lists of "never say X" prime the model to say X.
- Examples must be original. Never paste a creator's script.
- Every factual claim about people, psychology, or platforms carries a grade: `[A]` `[B]` `[C]` `[D]` (see architecture §6).
- Model-specific facts carry `verified:` and sources.

## Links

- Relative links only, inside the skill folder. **(enforced)**
- Other skills: by name in backticks, never by path.

## Scripts

- Python 3.9+ stdlib only, or POSIX shell. No `pip install` for core features.
- `--help` works. Errors say what to do next.
- Read user overrides from `.creator/` when it makes sense (e.g. `slop_check.py` reads `.creator/kill-list.txt`).

## Status lifecycle

| Status | Needs |
|---|---|
| `alpha` | Procedure + floor written. Knowledge may be thin. |
| `beta` | References graded. ≥ 5 eval cases in `evals/<name>.md`. |
| `stable` | Eval results show it beats a no-skill baseline on blind review. Used on real published content. |

## Checklist for a PR that adds or changes a skill

- [ ] Validator passes
- [ ] `slop_check.py` run on new prose
- [ ] Description is trigger-first
- [ ] Claims graded, model facts dated
- [ ] Eval cases added or updated
- [ ] README catalog and `marketplace.json` updated (new skills)
- [ ] `CHANGELOG.md` entry
