# Contributing

## Your first contribution

You can help without writing code. [Open an issue](https://github.com/novincode/creator-skills/issues/new/choose) to share a broken step, a confusing line, or the result of a small experiment. You’ll need a free GitHub account to post it.

If you have a text fix, open the file on GitHub and use the pencil icon. GitHub may ask you to make a **fork**, which is your own copy of the project. Make your edit, choose **Propose changes**, and open a **pull request** so a maintainer can review it. In the description, say what you changed and why. For a bigger idea, start with an issue so we can agree on the scope.

The checks below apply to changes in the repository. A typo, broken-link report, or first experiment is a welcome place to start.

Thanks for helping. This pack gets better through evidence, so the most valuable contributions are the ones that test or prove something.

## Best first contributions

| Contribution | How | Template |
|---|---|---|
| **Teardown** of an outlier video | Follow the schema in `skills/content-research/references/teardown-schema.md`, file in `bank/teardowns/` | "Teardown" issue / PR |
| **Eval result** | Run a skill's cases vs. a no-skill baseline (see `evals/README.md`) | `evals/results/<skill>/` |
| **Model card refresh** | Update a card from official docs, set the verified date | "Model docs outdated" issue |
| **Kill-list entry** | Add a machine-writing tell with a replacement to `skills/human-writing/assets/kill-list.txt` | PR |
| **Skill fix** | Something a skill gets wrong, with an example | "Skill feedback" issue |

## Rules

1. **Run the checks** before opening a PR:
   ```bash
   python3 scripts/validate_skills.py
   python3 skills/human-writing/scripts/slop_check.py --docs <changed .md files>
   ```
2. **Grade claims:** `[A]` measured, `[B]` bank pattern, `[C]` practitioner lore, `[D]` hypothesis.
3. **No copyrighted scripts.** Quotes ≤ 25 words, ≤ 2 per teardown. No transcripts, media, thumbnails or frames from others' videos.
4. **No invented facts** in examples. Real events need sources.
5. **Model facts need dates** and official sources.
6. **Follow the authoring standard** for skills: [docs/authoring.md](docs/authoring.md).

## Commits

[Conventional commits](https://www.conventionalcommits.org/): `feat(hook-craft): ...`, `fix(slop-check): ...`, `docs: ...`, `research(bank): ...`, `eval(story-craft): ...`. Add a line to `CHANGELOG.md` under **Unreleased**.

## Using an AI to contribute

Point it at [AGENTS.md](AGENTS.md). It explains the roles (researcher, skill author, evaluator, docs refresher) and loads the right maintainer skill for each.
