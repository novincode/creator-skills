# Install

## Claude Code: plugin marketplace

```bash
/plugin marketplace add novincode/creator-skills
/plugin install creator@creator-skills
```

Skills are then available as `creator:<skill-name>` and trigger automatically from what you ask. Update with `/plugin marketplace update creator-skills`.

## Any agent: skills CLI

[vercel-labs/skills](https://github.com/vercel-labs/skills) installs Agent Skills into ~40 agents.

```bash
npx skills add novincode/creator-skills                      # interactive
npx skills add novincode/creator-skills -g                   # global (all projects)
npx skills add novincode/creator-skills -a claude-code -y    # one agent, no prompts
npx skills add novincode/creator-skills --skill human-writing --skill hook-craft
npx skills add novincode/creator-skills --list               # see what's inside
```

Typical install locations (the CLI handles this):

| Agent | Project | Global |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex, Cursor, Gemini CLI, Copilot, OpenCode | `.agents/skills/` | agent-specific (see the CLI docs) |

The repo's maintainer skills in `.claude/skills/` are marked internal and aren't installed.

## Manual

```bash
git clone https://github.com/novincode/creator-skills.git
cp -R creator-skills/skills/* ~/.claude/skills/
```

Each folder under `skills/` is self-contained. Copy only the ones you want; skills mention each other by name and still work alone.

## Claude apps

Zip a skill folder (the folder itself, with `SKILL.md` at its top level) and upload it where your Claude app lets you add custom skills. Check the current Claude help center for where that setting lives in your plan.

## Optional tools

| Tool | Used by | Install |
|---|---|---|
| Python 3.9+ | `slop_check.py`, `yt_fetch.py`, validator | preinstalled on most systems |
| yt-dlp | `content-research` (`yt_fetch.py`) | `brew install yt-dlp` or `pip install -U yt-dlp`. Keep it updated; YouTube changes often. |
| ffmpeg | frame sampling for teardowns of your own videos | `brew install ffmpeg` |
| YouTube Data API key | metadata at scale | Google Cloud Console → enable YouTube Data API v3 |

## Check it works

Ask your agent: "Set up my creator profile." The `creator` skill should start the six-question onboarding. Or run:

```bash
python3 ~/.claude/skills/human-writing/scripts/slop_check.py --self-test
```
