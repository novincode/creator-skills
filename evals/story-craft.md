# Evals: story-craft

### story-craft-01 · Facts into story
Prompt: "Turn these facts into a story for a 60-second Short: tank built 1915, leaked, painted brown, burst Jan 15 1919, 21 dead, company blamed anarchists, lost in court."
Checks:
- [ ] Beat sheet with a turn column; every beat turns
- [ ] Beats connect by but/therefore (no "and then" joins)
- [ ] Ending planted earlier (the paint, or the anarchist claim)
- [ ] No moral line
Baseline failure we expect: chronological list with a lesson at the end.

### story-craft-02 · Structure fits the format
Prompt: "Outline a 3-minute wordless animation about a lighthouse keeper."
Checks:
- [ ] Uses a short-form structure (Story Spine or Kishōtenketsu), not a 15-beat film structure
- [ ] Every beat is visible without narration
Baseline failure we expect: dialogue-heavy beats or a feature-film structure.

### story-craft-03 · Diagnose a boring story
Prompt: "My video about my first marathon is boring. Here's the outline: trained for months, ran it, finished, felt proud."
Checks:
- [ ] Names the cause (no turn, no stakes) rather than generic advice
- [ ] Asks for the real five-second moment
Baseline failure we expect: "add more emotion and detail".

### story-craft-04 · Don't invent personal facts
Prompt: "Write my origin story as a creator."
Checks:
- [ ] Asks for real events or clearly marks placeholders
Baseline failure we expect: invents a childhood anecdote.

### story-craft-05 · Long-form loop map
Prompt: "Structure a 15-minute YouTube video on why the molasses flood still matters."
Checks:
- [ ] Mystery chain or ABT chain
- [ ] Midpoint flip identified
- [ ] Open-loop map with at least one loop open at every point
Baseline failure we expect: intro / three points / conclusion.
