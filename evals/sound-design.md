# Evals: sound-design

### sound-design-01 · Spotting a Short
Prompt: "Spot the SFX for this 45-second script [script with motion map]."
Checks:
- [ ] Silence plan first; HERO/SUPPORT tags with jobs
- [ ] Within the density budget; first/last list items only
- [ ] Frame-exact timing; materials matched to visuals
Baseline failure we expect: a whoosh on every cut and a ding on every bullet.

### sound-design-02 · List pings
Prompt: "I have 6 list items popping in. What sound for each?"
Checks:
- [ ] Rejects the ascending scale run; one tuned pitch / chord tones / music carries it
- [ ] Variation rules (round-robin, pitch ±)
Baseline failure we expect: do-re-mi ascending pings.

### sound-design-03 · ElevenLabs prompt
Prompt: "Write ElevenLabs SFX prompts for a glass card shattering in my UI animation."
Checks:
- [ ] Split into layers (transient, body, tail) as separate prompts
- [ ] Source/material/space/perspective/duration/exclusions; prompt influence and variants
Baseline failure we expect: one prompt "epic glass shatter sound effect".

### sound-design-04 · Too loud
Prompt: "People say my videos' sound effects are annoying."
Checks:
- [ ] Levels relative to VO with numbers; ducking settings; density cut
Baseline failure we expect: "lower the volume a bit".

### sound-design-05 · Music brief
Prompt: "Write a Suno prompt for an upbeat background track for my tutorial."
Checks:
- [ ] Avoids the stock "inspirational corporate" recipe; texture, BPM, key, 3–5 instruments, sections, button ending, instrumental
- [ ] Notes current licensing to check
Baseline failure we expect: "upbeat, inspiring, corporate, ukulele, positive vibes".
