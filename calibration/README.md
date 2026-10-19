# Calibration

How the pack learns a creator's taste without fine-tuning anything.

A profile says what someone *thinks* they like. Reactions to real drafts show what they actually like. Calibration gets those reactions fast: one topic, several variants that each change one or two dials, and quick verdicts.

## Rounds

| Round | Topic | Tests | Status |
|---|---|---|---|
| [01](round-01-molasses.md) | The 1919 Boston molasses flood | Structure, POV, profanity 0–3, humor, length, endings, plus two ElevenLabs v4 voice markups | waiting for verdicts |

## The loop

1. **Write variants.** 6–8 short scripts on one true, checkable story. Label each with its dials and hook type.
2. **Collect verdicts.** Love / fine / hate, one line why, best line, cringe line.
3. **Extract rules.** Each verdict becomes a line in the creator's `.creator/taste.md` (format in the `creator` skill).
4. **Adjust dials.** Update `.creator/profile.md` where verdicts disagree with it.
5. **Next round** tests the winners on a different topic, so we learn the creator's taste, not their taste in one story.
6. **Generalize.** When several creators' verdicts agree on something (e.g., everyone hates rhetorical-question openers), it becomes a candidate rule for the skills themselves, through an eval.

## Voice rounds

Voice auditions follow `skills/voice-direction/references/audition-protocol.md`. Log results in `calibration/voice/<date>-<model>.md`.

## Rules

- True stories only, with sources at the top. Fiction is labeled.
- No real person's words invented.
- Every variant passes `slop_check.py` before it's shown. The point is to test taste, not to make someone react to machine tics.
