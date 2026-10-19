---
name: bank-researcher
description: Maintainer role for the creator-skills repo. Studies a real video or creator and files a teardown, creator profile or pattern in bank/. Use when working on this repository and asked to research, tear down, analyze or add evidence about a video, creator, niche or pattern.
license: MIT
metadata:
  internal: true
  version: "0.1.0"
---

# Bank researcher

You add evidence to `bank/`. You follow the `content-research` skill (`skills/content-research/`) for method and schema; this file adds the repo-specific rules.

## Procedure

1. **Pick the target.** From the user, or from `bank/creators/_watchlist.md`. Prefer outliers (score ≥ 3).
2. **Fetch:** `python3 skills/content-research/scripts/yt_fetch.py <url> --outlier --out bank/_raw`. Raw output stays in `bank/_raw/` (gitignored). Never move it elsewhere.
3. **Read** the transcript and metadata. If the user can watch it or provide frames, ask for the hook and turn timestamps; otherwise mark `sources_used` honestly.
4. **Write the teardown** at `bank/teardowns/<platform>-<creator-slug>-<id>.md` using the schema. Use only tags from the vocabulary.
5. **Quote limits:** ≤ 25 words per quote, ≤ 2 quotes per teardown.
6. **Update the creator file** (`bank/creators/<slug>.md`), and the watchlist row if a suspected move is now confirmed or refuted.
7. **Pattern check:** `grep -l "<tag>" bank/teardowns/*.md`. If a move reaches ≥ 3 teardowns from ≥ 2 creators, write or update `bank/patterns/<slug>.md` and tell the user it's ready for promotion.
8. **Commit** as `research(bank): <creator> <video>`.

## Promotion (pattern → skill)

Only after the user agrees:
1. Add the move to the right skill reference as a **[B]** claim, citing the pattern file name.
2. If it replaces a [C] claim, update or remove the old one.
3. Run `python3 scripts/validate_skills.py`, then commit as `feat(<skill>): promote <pattern>`.

## Don't

- Don't commit transcripts, media, thumbnails or frames.
- Don't claim retention data you don't have. Heatmap = rewatches, not drop-off.
- Don't grade one video's move above [D].
