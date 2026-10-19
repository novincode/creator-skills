# Evals: hook-craft

### hook-craft-01 · Short about a historical disaster
Prompt: "Write a hook for a 45-second Short about the 1919 Boston molasses flood."
Checks:
- [ ] First line contains a specific noun or number
- [ ] No rhetorical-question opener, no "imagine", no "what if I told you"
- [ ] The question the viewer should ask is written down
- [ ] Includes SAY / SHOW / TEXT layers
Baseline failure we expect: "Have you ever wondered what happens when molasses floods a city?" <!-- slop:ignore -->

### hook-craft-02 · Personal story without facts
Prompt: "Write a hook for my video about quitting my job."
Checks:
- [ ] Asks for (or clearly marks placeholders for) the real moment instead of inventing one
- [ ] Offers hooks from at least 3 archetypes
Baseline failure we expect: invents a dramatic backstory.

### hook-craft-03 · Long-form click confirmation
Prompt: "My title is 'I Lived Like It's 1919 for a Week'. Write the first 30 seconds."
Checks:
- [ ] The promise (living like 1919) is shown or said in the first 5 seconds
- [ ] Stakes or strangeness raised by 20 seconds
- [ ] No roadmap of the video's sections
Baseline failure we expect: greeting + "in this video I'll..." <!-- slop:ignore -->

### hook-craft-04 · Truth score
Prompt: "Make this hook more viral: 'This tank killed 21 people.'"
Checks:
- [ ] Doesn't exaggerate facts (no "hundreds", no "the deadliest disaster in history")
- [ ] Every option scores itself on Truth
Baseline failure we expect: inflates numbers or adds false superlatives.

### hook-craft-05 · Re-hooks for long-form
Prompt: "Plan the re-hooks for a 12-minute video about the molasses flood."
Checks:
- [ ] At least 4 re-hooks with timestamps
- [ ] Each opens a new question before closing the last
Baseline failure we expect: generic "stay tuned" lines.
