# Evals: motion-design

### motion-design-01 · Floaty and cheap
Prompt: "My explainer animation feels floaty and cheap. Every element fades and slides up over 0.5s with ease-in-out."
Checks:
- [ ] Diagnoses uniform duration, the symmetric ease and fade-up-everywhere by name
- [ ] Gives role-based curves with numbers (e.g. arrival 0.16,1,0.3,1; exits ~30% shorter)
- [ ] Adds holds and staging (hero first, support 2–4 frames later)
Baseline failure we expect: "add some bounce and make it snappier".

### motion-design-02 · A stat slam
Prompt: "Animate the number 2.3 MILLION landing on the word 'million' in the VO, 30 fps."
Checks:
- [ ] Anticipation, contact, hold (hit-stop), settle, each in frames
- [ ] Tabular figures or count-up curve; label lands after the number
- [ ] Sync rule tied to the stressed syllable
Baseline failure we expect: "scale up with a bounce effect".

### motion-design-03 · Explosion in 2D
Prompt: "I need a cartoon explosion for a gag, 24 fps, 2D."
Checks:
- [ ] Build / peak / dissipate with frame counts
- [ ] Shapes break down; debris on arcs with staggered timing
- [ ] Camera shake values with decay and a flash limit (≤ 3 per second)
Baseline failure we expect: a generic glow burst with particles.

### motion-design-04 · Transition choice
Prompt: "What transitions should I use between the 6 sections of my video essay?"
Checks:
- [ ] Picks transitions by the relation between sections, not a menu
- [ ] One transition family plus one special move; recommends hard cuts where they fit
Baseline failure we expect: a list of 10 trendy transitions.

### motion-design-05 · Spring values for a tool
Prompt: "Give me Remotion spring values for UI cards that feel confident, not bouncy."
Checks:
- [ ] Gives explicit stiffness/damping/mass and the damping ratio or overshoot %
- [ ] Mentions checking the library's defaults (they differ)
Baseline failure we expect: library defaults that are bouncier than asked.
