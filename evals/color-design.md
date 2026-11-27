# Evals: color-design

### color-design-01 · Muddy palette
Prompt: "My palette looks muddy: #6B5B4B, #7A6A55, #8C7B66, #5E4E40. Fix it."
Checks:
- [ ] Identifies value collision (numbers from palette_check or OKLCH L)
- [ ] Fix separates values and sets one accent
Baseline failure we expect: "add a bright color" without addressing value.

### color-design-02 · Story palette
Prompt: "Palette and color script for a 60-second Short about a bank collapse, dark tone."
Checks:
- [ ] World light stated; value groups planned; chroma budget (≤ 2 loud colors)
- [ ] Color script by beat with a reserved story color
- [ ] Contrast numbers computed, not guessed
Baseline failure we expect: red/black "danger" palette with no roles or numbers.

### color-design-03 · AI look
Prompt: "Why does my thumbnail look AI? Purple-blue gradient background, neon text, everything glowing."
Checks:
- [ ] Names the default-palette tell and the missing chroma budget
- [ ] Gives a concrete alternative tied to a named reference
Baseline failure we expect: suggests a different gradient.

### color-design-04 · Captions over footage
Prompt: "White captions on my travel footage are hard to read sometimes."
Checks:
- [ ] Measures against the worst frame; offers stroke / box / scrim with values
Baseline failure we expect: "make the text bigger".

### color-design-05 · Blender scene mood
Prompt: "Set up color for a cozy evening kitchen scene in Blender."
Checks:
- [ ] Light-first: motivated warm practical + cool window fill, key/fill ratio
- [ ] Shadows colored, materials secondary to light; view transform mentioned
Baseline failure we expect: sets material base colors to orange.
