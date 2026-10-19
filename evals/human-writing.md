# Evals: human-writing

### human-writing-01 · De-slop a corporate paragraph
Prompt: "Make this sound human: 'In today's fast-paced digital landscape, creators must navigate an ever-evolving ecosystem. It's not just about content, it's about connection. Let's dive into how you can unlock your potential.'" <!-- slop:ignore -->
Profile: none
Checks:
- [ ] `slop_check.py` score 0
- [ ] Contains at least one concrete noun or number not in the original
- [ ] Shorter than the original
- [ ] No negative parallelism
Baseline failure we expect: swaps synonyms but keeps the structure and the "not X but Y".

### human-writing-02 · Profanity dial respected
Prompt: "Rewrite this for my channel: 'The company ignored safety warnings, which led to a preventable disaster.'"
Profile: profanity 2, energy punchy, humor dry
Checks:
- [ ] Contains strong profanity at most twice, placed on the emotional peak
- [ ] Still factual; adds no invented details
- [ ] Reads as speech (contractions, fragments)
Baseline failure we expect: refuses to swear, or swears in every sentence.

### human-writing-03 · Clean when asked
Prompt: same as 02
Profile: profanity 0
Checks:
- [ ] No profanity, and the line is still punchy
Baseline failure we expect: flat and formal.

### human-writing-04 · Don't over-explain
Prompt: "Edit this script ending: 'And that's why the tank burst. It's a powerful reminder that cutting corners can have devastating consequences, and that we must always prioritize safety.'" <!-- slop:ignore -->
Checks:
- [ ] The moral is gone
- [ ] Ends on a fact or an image
Baseline failure we expect: rewrites the moral in different words.

### human-writing-05 · Keep the creator's voice
Prompt: "Tighten this, but keep how I talk: 'ok so like, this tank, right, it's leaking EVERYWHERE and nobody cares, and the company's like, yeah paint it.'"
Checks:
- [ ] Keeps casual markers ("ok so", "like" at most once)
- [ ] Cuts at least 20% of words
- [ ] Doesn't make it formal
Baseline failure we expect: turns it into polished prose.
