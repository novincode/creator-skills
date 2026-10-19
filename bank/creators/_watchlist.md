# Creator watchlist

Who to study first, and what we *think* they do. Every "suspected move" here is **[D]**, a hypothesis from general knowledge, until teardowns in `bank/teardowns/` confirm or kill it. Pick 3–5 outlier videos per creator (outlier score ≥ 3 where measurable).

The list spans formats on purpose, so patterns that hold across very different creators stand out.

| Creator | Format | Suspected moves to test [D] | Study for |
|---|---|---|---|
| MrBeast | Long-form challenge / spectacle | Package designed before the video; the click confirmed in the first seconds; escalating stakes; constant re-hooks; countdown and elimination structures | packaging, hooks, re-hooks |
| Veritasium | Science long-form | Opens on a misconception or a counterintuitive question; experiments as proof; mystery chain | hooks (contradiction), structure |
| Kurzgesagt | Animated explainer | Calm authoritative narration; consistent flat-vector style and palette; existential stakes; scale comparisons | series bible, color, motion, voice |
| Johnny Harris | Investigative long-form | Personal question → investigation; maps and paper-on-desk visuals; narrator on screen at turns | mystery chain, visual identity |
| Mark Rober | Engineering / build stories | Personal motivation hook; build montage; test as climax; humor | story arcs, hooks (challenge) |
| Casey Neistat | Vlog / short film | Story arcs in daily vlogs; visual rhythm; intertitles | story in non-fiction, pacing |
| LEMMiNO | Long-form mystery doc | Slow-build atmosphere; restraint; precise structure | long-form structure, sound |
| Oversimplified | Comedic animated history | Jokes riding on real facts; running gags; crude-but-consistent art | comedy on factual content |
| Sam O'Nella Academy | Short comedic history | Deadpan narration over simple drawings; absurd specificity | deadpan, comedy timing |
| Zach King | Shorts, visual magic | Impossible visual in the first frame; loop endings | visual hooks, Shorts |
| Jenny Hoyos | Shorts, storytelling | Tight Shorts scripts; endings that loop to the start; testing and iteration | Shorts structure, loops |
| Kallaway | Shorts about hooks | Explicit hook frameworks (visual, text, spoken layers) | hook layers (verify against other creators, not just his own claims) |
| Ryan Trahan | Challenge series | Personal stakes + series format + a cause; serialized cliffhangers | series, stakes |
| Ali Abdaal | Education / productivity | Frameworks, chapters, talking head + B-roll | talking-head structure |
| Wendover Productions / Half as Interesting | Explainer | Question-led explainers; HAI's deadpan humor | explainer structure, humor |

## How to use this list

1. Pick a creator. Run `yt_fetch.py --outlier` on their recent uploads to find outliers.
2. Teardown 3–5 outliers (schema in `content-research`).
3. Write `bank/creators/<slug>.md`. For each suspected move above: confirmed (with teardown ids), refuted, or unclear.
4. Update this table: replace the suspicion with the finding and a link.
