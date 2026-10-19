# Roadmap

Every phase ends with a **gate**: something measurable that must be true before the next phase starts. "We wrote more prompts" isn't progress. "The skill beat baseline in blind tests" is.

## v0.1 · Foundation (this release)

- [x] Architecture, authoring standard, decision log
- [x] 17 skills: router, 7 writing, 6 production, consistency, research, meta
- [x] `.creator/` profile, taste log, series bible templates
- [x] `slop_check.py` (AI-tell checker) and `yt_fetch.py` (teardown data)
- [x] Evidence bank schema, grades, copyright policy, creator watchlist
- [x] Calibration round 01 (8 variants + 2 ElevenLabs v4 markups)
- [x] Eval cases for 5 core skills
- [x] Validator + CI
- [x] ElevenLabs model card verified (Eleven v4, 2026-10-19)

**Gate:** validator passes; the pack installs with both Claude plugin and `npx skills`.

## v0.2 · Taste lock

- [ ] Run calibration round 01 with a real creator; write `taste.md` rules
- [ ] Round 02 (different topic, winners from round 01) and round 03
- [ ] First ElevenLabs v4 audition: 3 voices × 2 settings × the E1–E10 expression grid; log results
- [ ] First eval run: `human-writing`, `hook-craft`, `script-writing` vs. baseline on two models

**Gate:** each of the three writing skills wins ≥ 3/5 blind cases against baseline. Verdict rules from 3 rounds are stable (round 03 doesn't contradict round 01).

## v0.3 · Evidence bank

- [ ] 30 teardowns: 10 Shorts, 10 long-form, 5 animation, 5 documentary/explainer
- [ ] 10 creator profiles from the watchlist, suspected moves confirmed or refuted
- [ ] First 5 patterns promoted to [B]; hook and story references updated with citations
- [ ] Heatmap study: what happens at "most replayed" moments across 20 videos

**Gate:** at least 5 claims in `hook-craft` and `story-craft` are [B] with linked evidence; at least 2 [C] claims have been corrected or removed because the bank disagreed.

## v0.4 · Production

- [ ] Model cards verified for the top 3 image models, top 3 video models, and one music/SFX vendor
- [ ] End-to-end test on 3 real videos: script → storyboard → prompt pack → VO pack → published
- [ ] `storyboarding`, `visual-prompting`, `voice-direction` eval cases + results
- [ ] Motion, color, sound: reference files with graded claims, eval cases

**Gate:** 3 videos shipped using the pack end to end; production skills reach `beta`.

## v0.5 · Consistency

- [ ] Series bible used across 5 episodes of one series
- [ ] Bible drift check run on every episode; false-positive rate noted
- [ ] Characters: consistency workflow tested on one AI-generated character across 5 episodes

**Gate:** a viewer can't tell which of 5 episodes was made first by style alone.

## v1.0 · Stable core

- [ ] Core writing skills `stable`: beat baseline ≥ 4/5 on two model families, used on published content
- [ ] Contributor docs proven: at least 3 outside contributors merged a teardown or eval
- [ ] Translations of `human-writing` dials and kill list for at least 2 languages

## Later (decide with evidence, not vibes)

| Idea | Build it when |
|---|---|
| MCP server for bank search | Bank > ~500 teardowns and grep stops being enough |
| Generation tooling (ElevenLabs / image / video API calls from scripts) | The prompt packs are proven and people want one-command production |
| npm / pip CLI (`creator init`, `creator check`) | There's stateful tooling worth distributing (profile wizard, bank search) |
| Language packs (human-writing for other languages) | A native speaker writes the kill list and dials; evals exist in that language |
| Platform packs (TikTok, LinkedIn, podcasts) | Teardowns show platform-specific patterns big enough to need their own references |

---

## Roadmap by engine

| Engine | Study | Evidence needed | Done when |
|---|---|---|---|
| **Story** | McKee, Storyworthy, Story Circle, Kishōtenketsu; outlier long-form videos | Turn-rate per beat in 20 teardowns | Beat sheets from the skill win blind tests vs. baseline |
| **Hooks** | Information-gap research, 50 outlier hooks across formats | Hook archetype tags with outlier scores | 5+ hook claims at [B] |
| **Script** | Read-aloud tests, wpm by format, retention screenshots from real creators | Creator-provided retention graphs for 10 videos | Script timing within ±10% of real runtime |
| **Human writing** | Wikipedia "Signs of AI writing", humanizer projects, our own edits | Kill-list hit rates in baseline vs. skill outputs | slop score near 0 with no taste loss |
| **Voice** | ElevenLabs v4 docs, audition logs | 3 audition logs, the E1–E10 grid on 3 voices | Locked voice setups that a listener can't pick as AI in a 30 s blind test |
| **Visual** | Official prompting guides per model; the anti-AI-look list | Shot logs: rounds per accepted shot | Average ≤ 2 rounds per accepted shot |
| **Motion** | 12 principles, motion systems from design teams, kinetic type studies | Before/after motion specs reviewed by a motion designer | A motion designer approves specs without rewriting |
| **Color** | Color scripts, WCAG, thumbnail studies | Palette + contrast reports on 10 thumbnails | Contrast always computed, thumbnails pass phone-size test |
| **Sound** | Mixing standards, platform loudness docs, AI music/SFX docs | Cue sheets used on shipped videos | Mix notes from the skill need no correction from an editor |
| **Comedy** | Joke structure (Dean), benign violation research, comedic channels | Laugh tests: which generated jokes a human marks as funny | ≥ 30% of generated jokes marked funny by the creator |
| **Ideation** | Outlier idea patterns across niches | Ideas the creator would actually make | Creator picks a skill idea over their own in ≥ 1/3 of sessions |
| **Packaging** | Title/thumbnail teardowns with outlier scores; A/B results | YouTube Test & Compare results from real creators | Packaging claims at [B] |
| **Bible** | Real channel style guides | Drift checks across episodes | Bible check catches drift a human reviewer also flags |
| **Research** | yt-dlp, YouTube Data API, video-capable models | Teardown accuracy spot-checks vs. watching | Spot-checks find < 5% wrong timestamps |
| **Prompting** | Model docs, LLM-judge research | Prompt test suites | Prompts pass their own test inputs before delivery |

## Questions we answered while planning

**Should we get data APIs or scrape?** Use the official YouTube Data API for metadata at scale (free daily quota). Use yt-dlp locally for captions, chapters and the "most replayed" heatmap, for personal analysis only, with raw files kept out of git. Don't build or ship scrapers.

**Can an AI read and analyze YouTube videos?** Partly. It can read titles, descriptions, stats, transcripts and the replay heatmap, and it can look at frames you give it. It can't hear delivery or feel pacing from a transcript. Models that accept video input (Gemini can take YouTube URLs) can produce timestamped notes on visuals and audio; treat them as an assistant and spot-check. The best data, real retention graphs, only comes from creators sharing their own analytics.

**Should we copy successful scripts?** No. It's a copyright problem and it teaches the wrong thing. We copy *mechanisms*: structure, pacing, the psychology of the hook. The bank stores analysis and short quotes only.

**Should we ship an npm package?** Not yet. `npx skills add` and the Claude plugin marketplace already install the pack across most agents. A CLI earns its place when we have stateful tools to ship.
