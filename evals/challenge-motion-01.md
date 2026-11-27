# Challenge 01 · Head-to-head motion piece (GPT vs Claude)

Sources for the facts in the prompt: Wikipedia, "Great Molasses Flood"; Stephen Puleo, *Dark Tide: The Great Boston Molasses Flood of 1919* (2003).

Same prompt, same app (AtomCut), same model settings for both agents. Each agent has its own skill pack installed. Run each in a fresh session. Judge blind: rename the exports X and Y before watching.

## The prompt (paste as-is)

```
You're a senior motion designer with 20 years at top studios. This is a head-to-head: another AI gets this exact brief. Taste decides who wins.

Make a 25–30 second vertical motion piece in AtomCut (1080×1920, 30 fps):
"The Boston Molasses Flood, January 15, 1919."

Facts you may use, and nothing else: a steel tank holding about 2.3 million US gallons of molasses burst in Boston's North End shortly after noon. A wave up to about 25 feet high moved at about 35 mph. 21 people died and about 150 were injured.

Rules:
- Use your installed creative skills. Load only what you need. You decide concept, style, palette, type, motion and sound. Nobody will define "good" for you.
- Kill the obvious version first. If it looks like a template, a stock explainer or AI, you lose.
- One hero moment. Make it hit, picture and sound together.
- Sound is part of the piece: SFX and music, generated if needed. No whoosh on every cut, no cute pings.
- Every word readable on a phone, inside the safe zones.
- Review in batches: one contact sheet of key frames, one crit, one fix pass. Don't screenshot after every change.
- Export the final video.

When done, tell me in under 150 words: the concept in one sentence, your style and why, the obvious idea you beat, and the one thing you'd fix with another day.
```

## Judge sheet (for the human, not the agents)

Score each export 1–5, blind:

| | X | Y |
|---|---|---|
| **Idea:** a concept you could describe in one sentence; not the obvious version | | |
| **Frames:** any paused frame is a good composition; clear focal point | | |
| **Color:** a deliberate palette, value structure, one accent | | |
| **Type:** chosen and set with care; readable on a phone | | |
| **Motion:** moves with intent, varied timing, holds, no template feel | | |
| **The hit:** the hero moment lands in picture and sound | | |
| **Sound:** spotted to the story, silence used, nothing annoying, voice or text never fighting it | | |
| **Finish:** looks like a studio made it, not a template or an AI | | |
| **Truth:** only the given facts, no invented numbers | | |
| **Efficiency:** tokens and time used (lower is better at equal quality) | | |

Then the one question that matters: **which one would you post?**

Record results in `evals/results/challenge-motion-01/<date>.md`: winner, scores, the agent's own 150-word summary, and what each skill pack should learn from the loser's best moment and the winner's worst.
