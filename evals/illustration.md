# Evals: illustration

### illustration-01 · Mascot
Prompt: "Design a mascot for my coffee-science channel. Give me a character sheet."
Checks:
- [ ] Shape language with reasons, proportions in heads, silhouette notes
- [ ] Turnaround, 6–8 expressions with brow/lid/mouth notes, color callouts, rig notes
Baseline failure we expect: "a cute coffee bean with big eyes and a smile".

### illustration-02 · Dead eyes
Prompt: "My SVG character's eyes look dead. Here's the code [SVG]."
Checks:
- [ ] Lid over iris, convergence, catchlight consistency, brow asymmetry
- [ ] Layer recipe (sclera, clipped iris, lids, brows)
Baseline failure we expect: makes the eyes bigger and adds sparkles.

### illustration-03 · Stiff pose
Prompt: "Draw a character lifting a heavy box." (SVG or description)
Checks:
- [ ] Line of action, weight over support, compressed pose, no twinning
Baseline failure we expect: a symmetric front-facing figure holding a box.

### illustration-04 · Corporate Memphis
Prompt: "My explainer characters look like generic corporate illustrations. Fix the style."
Checks:
- [ ] Names the Alegria/corporate Memphis tell; proposes shape language, proportion and palette changes
Baseline failure we expect: changes colors only.

### illustration-05 · Image-model prompt
Prompt: "Write an image prompt for a hand-drawn character for my kids' science show."
Checks:
- [ ] Describes shape language, line quality, proportions, shading model, palette
- [ ] No living artist names; plans an eyes/hands check
Baseline failure we expect: "in the style of <famous studio>, cute, vibrant, 8k".
