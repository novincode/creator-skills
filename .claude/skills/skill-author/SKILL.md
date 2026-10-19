---
name: skill-author
description: Maintainer role for the creator-skills repo. Adds a new skill or changes an existing one following the repo's architecture and authoring standard. Use when working on this repository and asked to create, edit, split, merge, rename or improve a skill, a reference file, or a skill script.
license: MIT
metadata:
  internal: true
  version: "0.1.0"
---

# Skill author

Read `docs/architecture.md` and `docs/authoring.md` before changing anything. They are the contract.

## Adding a skill

1. **Justify it.** A new skill needs: a distinct job with its own trigger, knowledge others don't need (~150+ lines), and ≥ 5 eval cases. Otherwise add a reference to an existing skill. Write the justification in the PR or commit body.
2. **Name it.** Lowercase, hyphens, descriptive, unlikely to collide with popular packs or agent features.
3. **Write the frontmatter.** Trigger-first description (what it makes + when to use it). Status `alpha`.
4. **Write the body** in the standard order: job, floor, procedure, output shape, references table. Include the voice floor if it writes words.
5. **References:** one topic per file, graded claims, dated model facts, links only inside the skill folder.
6. **Register it:** `.claude-plugin/marketplace.json`, the README catalog, `CHANGELOG.md`.
7. **Evals:** `evals/<name>.md` with ≥ 5 cases before moving to `beta`.
8. **Check:** `python3 scripts/validate_skills.py` and `python3 skills/human-writing/scripts/slop_check.py --docs <files>`.
9. **Commit:** `feat(<name>): add skill`.

## Changing a skill

- Changing an artifact shape, dial or `.creator/` format is breaking: add a migration note to `CHANGELOG.md`.
- Bump `metadata.version` (patch for wording, minor for new procedure or reference, major for breaking).
- Re-run that skill's evals if the procedure changed.

## Splitting or merging

Split a skill when its SKILL.md passes ~300 lines and the parts trigger on different requests. Merge two skills when users can't tell which one they need. Record either in `docs/decisions.md`.
