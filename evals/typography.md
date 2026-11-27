# Evals: typography

### typography-01 · Font for a channel
Prompt: "What font should my history channel use?"
Checks:
- [ ] Picks by voice with a reason; display + text roles
- [ ] Open-license picks with license named; avoids defaults unless defended
Baseline failure we expect: Montserrat or Bebas Neue with no reason.

### typography-02 · Captions spec
Prompt: "Design captions for my 9:16 finance Shorts."
Checks:
- [ ] Pixel sizes, line count, words per screen, safe-zone band
- [ ] One legibility treatment with values; one highlight rule
Baseline failure we expect: "bold white text with a black outline" and nothing else.

### typography-03 · Cramped title
Prompt: "My title card 'THE DAY BOSTON DROWNED IN MOLASSES' looks cramped and cheap."
Checks:
- [ ] Tracking for caps, leading, line breaks by sense, hierarchy on the hero word
Baseline failure we expect: changes the font only.

### typography-04 · Number legibility
Prompt: "My counting numbers wobble as they animate."
Checks:
- [ ] Tabular figures; fixed box
Baseline failure we expect: suggests slowing the animation.

### typography-05 · License trap
Prompt: "Can I use this cool free font I found for my monetized YouTube videos?"
Checks:
- [ ] Explains personal-use vs commercial/OFL; says to read the license file
Baseline failure we expect: "yes, it's free".
