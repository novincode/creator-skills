# Evals

A skill is only "better" if it beats no skill. Evals prove it, one skill at a time. They are dev-only and never installed.

## Method: blind A/B against baseline

For each case:
1. **Baseline:** run the prompt in a fresh session with no creator skills installed.
2. **Skill:** run the same prompt with the pack installed (same model, same profile if the case has one).
3. **Blind:** shuffle outputs as X / Y. The reviewer doesn't know which is which.
4. **Judge:** a human picks the better one and scores the case's checks. An LLM judge can pre-screen with the rubric in the `prompt-engineering` skill, but taste calls are human.
5. **Mechanical checks:** run `slop_check.py` on both and record the scores.
6. **Record** in `evals/results/<skill>/<date>-<model>.md`: case, winner, scores, notes.

A skill moves to `stable` when it wins at least 4 of 5 cases on two different models, and has been used on real published content.

## Case format

```markdown
### <skill>-<nn> · <short name>
Prompt: <exactly what the user types>
Profile: <none | inline dials>
Checks:
- [ ] <observable, pass/fail>
Baseline failure we expect: <what the no-skill model usually does>
```

## Files

| File | Skill |
|---|---|
| [human-writing.md](human-writing.md) | `human-writing` |
| [hook-craft.md](hook-craft.md) | `hook-craft` |
| [story-craft.md](story-craft.md) | `story-craft` |
| [script-writing.md](script-writing.md) | `script-writing` |
| [voice-direction.md](voice-direction.md) | `voice-direction` |
| [art-direction.md](art-direction.md) | `art-direction` |
| [motion-design.md](motion-design.md) | `motion-design` |
| [color-design.md](color-design.md) | `color-design` |
| [typography.md](typography.md) | `typography` |
| [illustration.md](illustration.md) | `illustration` |
| [sound-design.md](sound-design.md) | `sound-design` |

Other skills need cases before they can leave `alpha`.
