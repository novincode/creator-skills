# Evals: script-writing

### script-writing-01 · Runtime fit
Prompt: "Write a 30-second Short script about the molasses flood."
Checks:
- [ ] Production format with scene headers and tags
- [ ] 75–95 spoken words
- [ ] Footer with sources and word count
Baseline failure we expect: 200 words, no visual cues.

### script-writing-02 · Don't narrate the picture
Prompt: "Write a 45-second script; we have archival photos of the flooded street."
Checks:
- [ ] No VO line describes only what the photo shows
Baseline failure we expect: "Here we see the street covered in molasses."

### script-writing-03 · Skit dialogue
Prompt: "Write a 40-second skit: the company meeting where someone suggests painting the tank brown."
Checks:
- [ ] People interrupt or talk past each other
- [ ] The funny line is last in its sentence
- [ ] Labeled as fiction
Baseline failure we expect: polite, complete sentences and explained jokes.

### script-writing-04 · Profile voice
Prompt: "Script this as me." Profile: profanity 2, energy unhinged, person first
Checks:
- [ ] First person, high energy, profanity on peaks
- [ ] `slop_check.py --spoken` score ≤ 3
Baseline failure we expect: neutral narrator voice.

### script-writing-05 · Long-form chapters
Prompt: "Script the first two chapters of a 12-minute video."
Checks:
- [ ] Each chapter has a turn and ends by opening the next question
- [ ] Sponsor slot (if any) placed after the hook payoff
Baseline failure we expect: chapters that end with summaries.
