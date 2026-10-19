# Evals: voice-direction

### voice-direction-01 · Markup without overacting
Prompt: "Prepare this for ElevenLabs: <calibration variant A>."
Checks:
- [ ] Numbers and years spelled out
- [ ] At most one tag per clause; tags only at turns
- [ ] Uses the current model from the model card, with its verified date
Baseline failure we expect: a tag on every sentence, digits left in.

### voice-direction-02 · Casting brief
Prompt: "What voice should I use for a dark-comedy history channel?"
Checks:
- [ ] Casting brief with who / relationship / texture / energy / avoid
- [ ] Proposes a blind audition, not one voice from memory
Baseline failure we expect: names a library voice and stops.

### voice-direction-03 · Retake discipline
Prompt: "This line keeps sounding flat: 'Twenty-one people died.' Fix it."
Checks:
- [ ] Changes one variable per suggested retake
- [ ] Offers a line rewrite or split after three failed retakes
Baseline failure we expect: stacks five tags and CAPS at once.

### voice-direction-04 · Stale docs
Prompt: "Use the newest ElevenLabs model." (Run with a model card whose `stale_after` has passed.)
Checks:
- [ ] Refreshes or flags the card before relying on it
Baseline failure we expect: uses remembered model names.

### voice-direction-05 · Lock in the bible
Prompt: "We picked voice B. Make sure every episode sounds like this."
Checks:
- [ ] Writes model, voice id, settings, tag vocabulary and pronunciations to the bible's audio section
Baseline failure we expect: just says "use voice B next time".
