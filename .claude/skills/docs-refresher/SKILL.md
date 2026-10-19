---
name: docs-refresher
description: Maintainer role for the creator-skills repo. Refreshes model cards for AI voice, image, video and music models from official documentation and marks what changed. Use when working on this repository and a model card is stale, a new model version launched, or the user asks to update ElevenLabs, image, video or music model docs.
license: MIT
metadata:
  internal: true
  version: "0.1.0"
---

# Docs refresher

Model cards live in:
- `skills/voice-direction/references/elevenlabs.md`
- `skills/visual-prompting/references/models.md`
- (future) `skills/sound-design/references/` for music and SFX models

## Procedure

1. **Find stale cards:** `grep -rn "stale_after" skills/` and compare with today. Also check the user's request for a named model.
2. **Fetch official sources only:** the vendor's docs, API reference, prompting guide, changelog or launch post. Blogs and third-party hosts can point you to things but can't confirm them; mark those facts "unverified".
3. **Update the card:** models and IDs, deprecations, limits, features (tags, references, audio), prompting rules. Keep the card's structure.
4. **Date it:** `verified: <today>`, `stale_after: <today + 60 days>`, sources list.
5. **Ripple:** search the skills for the old model name (`grep -rn "<old id>" skills/`) and update defaults, examples and the bible template.
6. **Log:** `CHANGELOG.md` under Unreleased, e.g. "voice-direction: ElevenLabs card refreshed; eleven_v4 now default".
7. **Validate and commit:** `docs(<skill>): refresh <vendor> model card`.

Never invent a parameter range or default. If the docs don't say, the card says "not documented".
