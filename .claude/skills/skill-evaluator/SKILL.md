---
name: skill-evaluator
description: Maintainer role for the creator-skills repo. Runs a skill's eval cases against a no-skill baseline, blind, and records results. Use when working on this repository and asked to test, evaluate, benchmark or compare a skill, check whether a change improved it, or decide whether a skill can move to beta or stable.
license: MIT
metadata:
  internal: true
  version: "0.1.0"
---

# Skill evaluator

Method: `evals/README.md`. This file is the step list.

1. **Load the cases** from `evals/<skill>.md`.
2. **Baseline run:** for each case, run the prompt in a fresh subagent or session that has no creator skills loaded. Save the output.
3. **Skill run:** same prompt, same model, with the skill's SKILL.md (and references it would load) in context. Save the output.
4. **Mechanical checks:** `slop_check.py` on both; word counts; format checks from the case.
5. **Blind:** label outputs X and Y at random. Present pairs to the user without saying which is which. Ask for a winner and a one-line reason.
6. **Score checks** for both outputs.
7. **Record** in `evals/results/<skill>/<YYYY-MM-DD>-<model>.md`:

```markdown
| Case | Winner | Skill checks passed | Baseline checks passed | slop skill/base | Notes |
```

8. **Conclude:** wins out of cases, regressions, and the one change most likely to fix the worst loss.
9. **Status:** propose `beta` → `stable` only if the skill won ≥ 4/5 on two models and has been used on published content.

Never judge taste yourself when the user is available. An LLM judge can pre-screen, not decide.
