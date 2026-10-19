# The bank

Evidence for the pack. Every claim a skill makes about "what works" should trace back to something here, or be graded as lore.

The bank is dev-only. It is never installed with the skills. Knowledge reaches users through **promotion**: teardown → pattern → skill reference.

```
bank/
├── teardowns/   one file per studied video
├── creators/    one file per studied creator, plus _watchlist.md
├── patterns/    moves seen in ≥ 3 teardowns across ≥ 2 creators
└── _raw/        transcripts, metadata dumps (gitignored, never committed)
```

Schemas and the tag vocabulary live in the `content-research` skill: `skills/content-research/references/teardown-schema.md`. The maintainer procedure is `.claude/skills/bank-researcher/SKILL.md`.

## Evidence grades

| Grade | Means |
|---|---|
| **A** | Measured: peer-reviewed research or data the platform publishes |
| **B** | A pattern file in this bank: ≥ 3 teardowns, ≥ 2 creators |
| **C** | Practitioner consensus, not measured |
| **D** | Hypothesis |

A pattern is promoted to **B** only when its evidence list meets the bar. If a later teardown contradicts it, add it under `counter_examples` and reconsider the grade.

## Copyright

We study videos to learn mechanisms. We don't republish them.

- **Allowed in the repo:** structure, beat maps, timestamps, mechanism tags, descriptions of visuals, view counts with capture dates, and quotes of **≤ 25 words, at most 2 per teardown**, for commentary.
- **Never in the repo:** full or partial transcripts beyond those quotes, downloaded video or audio, thumbnails, frames from other people's videos.
- **Raw material** stays in `bank/_raw/` (gitignored) on the researcher's machine.

This keeps the repo publishable and forces the useful part of the work: extracting *why*, not copying *what*.

## Bias warning

The bank studies winners. Plenty of videos that used the same moves flopped. When possible, pair an outlier teardown with a normal video from the same channel and note what differs.
