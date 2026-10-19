<div align="center">

# Creator Skills

**A creative team for your AI: storyteller, hook writer, scriptwriter, storyboard artist, voice director and researcher.**
**Built to make content that sounds like a person wrote it.**

[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-black)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/skills-17-blue)](#the-team)
[![Version](https://img.shields.io/badge/version-0.1.0-orange)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-codeideal-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/codeideal)

</div>

---

Most AI scripts are easy to spot. They open with "Ever wondered...", say everything twice, use words nobody says out loud, end with a moral, and won't swear even when a real person obviously would.

This pack fixes that. It gives Claude, Codex, Cursor, Gemini or any agent that reads [Agent Skills](https://agentskills.io/specification) a set of specialists who know the craft:

- **Story** that turns, beat by beat, instead of a list of facts
- **Hooks** that open a question a stranger needs answered
- **Scripts** written for the ear, timed to the second
- **Storyboards** where every shot has a reason to exist
- **Voice direction** for ElevenLabs and other TTS, including Eleven v4 audio tags
- **Visual, motion, color and sound direction** with prompts for current generation models
- **Consistency** across episodes through a series bible
- **Research** that breaks down why viral videos work, with evidence graded honestly

And it learns **your** taste. Your voice, swearing level, energy and hates live in a `.creator/` folder in your project, and every reaction you give gets written down as a rule.

## The team

| Skill | Role | Status |
|---|---|---|
| [`creator`](skills/creator) | **Showrunner.** Runs the whole pipeline, routes to specialists, remembers your taste | alpha |
| **Writing** | | |
| [`human-writing`](skills/human-writing) | Kills AI tells. Plain words, real rhythm, a profanity dial. Ships a slop checker. | beta |
| [`story-craft`](skills/story-craft) | Story structure for Shorts, YouTube, film, animation, ads, docs | beta |
| [`hook-craft`](skills/hook-craft) | First seconds and re-hooks. 14 archetypes and the psychology behind them | beta |
| [`script-writing`](skills/script-writing) | Spoken scripts in a production format every other skill can read | beta |
| [`comedy-writing`](skills/comedy-writing) | Jokes built from mechanics (misdirection, specificity, timing), not puns | alpha |
| [`creative-ideation`](skills/creative-ideation) | Gets past the first obvious ideas everyone has | alpha |
| [`packaging`](skills/packaging) | Titles, thumbnails, first frames, the promise | alpha |
| **Production** | | |
| [`storyboarding`](skills/storyboarding) | Shot lists with intent. Bans stock-footage clichés | alpha |
| [`voice-direction`](skills/voice-direction) | Casting, TTS markup, ElevenLabs v4 tags, blind auditions | beta |
| [`visual-prompting`](skills/visual-prompting) | Image and video prompts, consistency, an iteration loop that doesn't get stuck | alpha |
| [`motion-design`](skills/motion-design) | Timing, easing, kinetic type, motion specs | alpha |
| [`color-design`](skills/color-design) | Palettes with roles, color scripts, contrast | alpha |
| [`sound-design`](skills/sound-design) | Music cues, SFX, silence, loudness, AI music and SFX prompts | alpha |
| **Consistency, research, meta** | | |
| [`series-bible`](skills/series-bible) | One source of truth for a series: format, look, sound, voice IDs | alpha |
| [`content-research`](skills/content-research) | Video teardowns, outlier scores, creator studies, patterns | alpha |
| [`prompt-engineering`](skills/prompt-engineering) | Prompts for other AIs, with the failure modes that wreck them | alpha |

**Status** means: `alpha` works but knowledge is thin or untested, `beta` has graded references and eval cases, `stable` has beaten a no-skill baseline in blind tests. Nothing is stable yet. That's the honest state of v0.1.

## Install

**Claude Code** (plugin marketplace):
```bash
/plugin marketplace add novincode/creator-skills
/plugin install creator@creator-skills
```

**Any agent** ([skills CLI](https://github.com/vercel-labs/skills), works with Claude Code, Codex, Cursor, Gemini CLI, Copilot and more):
```bash
npx skills add novincode/creator-skills
```
Add `-g` for all projects, `-a claude-code` to pick an agent, `--skill hook-craft` for one skill.

**Manual:** copy any folder from `skills/` into your agent's skills folder (for Claude Code: `~/.claude/skills/` or `.claude/skills/`).

More options and troubleshooting: [docs/install.md](docs/install.md).

## Use it

Just ask. The skills trigger on what you say:

```
Make me a 45-second Short about the 1919 Boston molasses flood.
Give me 10 hooks for this video. None of that "ever wondered" crap.
This script sounds like AI. Fix it. I swear a lot, keep that.
Storyboard this script for 9:16.
Mark this up for ElevenLabs v4 and give me three casting options.
Break down why this video got 10x the channel's normal views: <url>
Set up my creator profile.
```

### Teach it your taste

```
Set up my creator profile.
```
Six questions, then a `.creator/` folder in your project:

| File | What |
|---|---|
| `.creator/profile.md` | Niche, audience, voice dials (profanity 0–3, energy, humor), red lines |
| `.creator/taste.md` | Every "love this / hate this" you say, turned into a rule. Outranks the profile. |
| `.creator/bible.md` | Your series bible: format, palette, fonts, motion, voice ID, music |
| `.creator/kill-list.txt` | Your own banned words, read by the slop checker |

Want to calibrate fast? Read [calibration/round-01-molasses.md](calibration/round-01-molasses.md): one true story written eight ways, from clean documentary to fully unhinged, plus two ElevenLabs markups. Tell the AI which ones you love and hate, and why.

### The slop checker

```bash
python3 skills/human-writing/scripts/slop_check.py script.md
```
Flags machine-writing tells: inflated words, "it's not X, it's Y", fake-suspense questions, monotone sentence length, rule-of-three habits, mic-drop endings. Standard library only. A clean score doesn't make writing good, it just removes the obvious marks.

## How it's built

```
skills/        shipped: 17 skills, each self-contained (SKILL.md + references + scripts + assets)
.creator/      yours: profile, taste, bible (lives in your project, never in this repo)
bank/          evidence: teardowns of real videos, creator studies, patterns   (dev only)
calibration/   taste rounds                                                     (dev only)
evals/         blind A/B tests vs. no-skill baseline                            (dev only)
```

The ideas that hold it together:

- **Skills are verbs, references are nouns.** Each skill is one job a specialist does. Knowledge loads only when needed, so the pack stays light on context.
- **Taste is data.** The pack has no fixed personality. It reads yours.
- **Evidence earns its way in.** Every claim is graded: **[A]** measured research, **[B]** seen in ≥ 3 teardowns across ≥ 2 creators, **[C]** practitioner lore, **[D]** hypothesis. Lore isn't dressed up as science.
- **Fresh model docs.** Voice, image and video model cards carry a `verified` date. Stale cards get refreshed from official docs before use.
- **No copied scripts.** The bank stores analysis (beat maps, timestamps, mechanisms), never other creators' words.

Full design: [docs/architecture.md](docs/architecture.md) · Decisions: [docs/decisions.md](docs/decisions.md) · Roadmap: [ROADMAP.md](ROADMAP.md)

## Contributing

The most useful contributions right now:
1. **Teardowns** of outlier videos (schema in `content-research`). This is how [C] lore becomes [B] evidence.
2. **Eval results**: run a skill against a baseline and record who won.
3. **Model card refreshes** when ElevenLabs, image or video models change.

See [CONTRIBUTING.md](CONTRIBUTING.md). AI agents working on this repo: start with [AGENTS.md](AGENTS.md).

## Support

If this saves you time or makes your content better:

<a href="https://buymeacoffee.com/codeideal"><img src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-codeideal-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee"></a>

Or use the **Sponsor** button at the top of the repo.

## License

[MIT](LICENSE). Use it, fork it, ship it.
