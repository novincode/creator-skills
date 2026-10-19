#!/usr/bin/env python3
"""Validate every skill in skills/ against the Agent Skills spec and this repo's authoring standard.

Usage: python3 scripts/validate_skills.py [--strict]
  --strict  treat warnings as errors

Checks
  - SKILL.md exists with YAML front matter
  - name: 1-64 chars, a-z 0-9 and single hyphens, matches the folder
  - description: present, <= 1024 chars, no angle brackets
  - metadata.status in {alpha, beta, stable}; metadata.category in the allowed set
  - body: warn above 300 lines, fail above 500
  - relative links resolve and stay inside the skill folder
  - .claude-plugin/marketplace.json lists exactly the skills on disk
  - README.md mentions every skill
  - maintainer skills in .claude/skills are marked metadata.internal: true
Python 3.9+, standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
STATUSES = {"alpha", "beta", "stable"}
CATEGORIES = {"router", "writing", "production", "consistency", "research", "meta"}

errors, warnings = [], []


def parse_front_matter(text):
    """Minimal YAML subset: top-level 'key: value' and one level of nested 'key: value' maps."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block, body = text[4:end], text[end + 4:].lstrip("\n")
    data, parent = {}, None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^(\s*)([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            continue
        indent, key, val = m.groups()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        val = re.sub(r"\s+#.*$", "", val) if not val.startswith(("\"", "'")) else val
        if indent:
            if parent is not None:
                data[parent][key] = val
        elif val == "":
            data[key], parent = {}, key
        else:
            data[key], parent = val, None
    return data, body


def check_links(skill_dir, path, text):
    for target in LINK_RE.findall(text):
        if re.match(r"^[a-z]+://|^mailto:|^#", target):
            continue
        target = target.split("#")[0]
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: link leaves the skill folder: {target}")
            continue
        if not resolved.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken link: {target}")


def check_skill(d):
    rel = d.relative_to(ROOT)
    f = d / "SKILL.md"
    if not f.is_file():
        errors.append(f"{rel}: missing SKILL.md")
        return
    fm, body = parse_front_matter(f.read_text(encoding="utf-8"))
    if fm is None:
        errors.append(f"{rel}/SKILL.md: missing or unterminated front matter")
        return
    name = fm.get("name", "")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{rel}: invalid name '{name}'")
    if name != d.name:
        errors.append(f"{rel}: name '{name}' must match folder '{d.name}'")
    desc = fm.get("description", "")
    if not desc:
        errors.append(f"{rel}: missing description")
    elif len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} chars (max 1024)")
    elif len(desc) > 600:
        warnings.append(f"{rel}: description is {len(desc)} chars (aim for < 600)")
    if "<" in desc or ">" in desc:
        errors.append(f"{rel}: description must not contain angle brackets")
    meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
    if meta.get("status") not in STATUSES:
        errors.append(f"{rel}: metadata.status must be one of {sorted(STATUSES)}")
    if meta.get("category") not in CATEGORIES:
        errors.append(f"{rel}: metadata.category must be one of {sorted(CATEGORIES)}")
    if not meta.get("version"):
        warnings.append(f"{rel}: metadata.version missing")
    lines = body.count("\n") + 1
    if lines > 500:
        errors.append(f"{rel}/SKILL.md: body is {lines} lines (max 500)")
    elif lines > 300:
        warnings.append(f"{rel}/SKILL.md: body is {lines} lines (target <= 300)")
    for md in d.rglob("*.md"):
        check_links(d, md, md.read_text(encoding="utf-8"))
    return name


def main():
    strict = "--strict" in sys.argv
    if not SKILLS.is_dir():
        sys.exit("error: skills/ not found")
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    names = [n for n in (check_skill(d) for d in dirs) if n]

    mp = ROOT / ".claude-plugin" / "marketplace.json"
    if mp.is_file():
        data = json.loads(mp.read_text(encoding="utf-8"))
        listed = {Path(s).name for p in data.get("plugins", []) for s in p.get("skills", [])}
        for n in sorted(set(names) - listed):
            errors.append(f"marketplace.json: skill '{n}' is not listed")
        for n in sorted(listed - set(names)):
            errors.append(f"marketplace.json: lists '{n}', which doesn't exist")
    else:
        errors.append(".claude-plugin/marketplace.json missing")

    readme = ROOT / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        for n in names:
            if f"`{n}`" not in text and f"/{n}" not in text:
                warnings.append(f"README.md: skill '{n}' not mentioned")

    internal = ROOT / ".claude" / "skills"
    if internal.is_dir():
        for d in sorted(p for p in internal.iterdir() if p.is_dir()):
            f = d / "SKILL.md"
            if not f.is_file():
                continue
            fm, _ = parse_front_matter(f.read_text(encoding="utf-8"))
            meta = (fm or {}).get("metadata") or {}
            if not isinstance(meta, dict) or meta.get("internal") != "true":
                errors.append(f".claude/skills/{d.name}: maintainer skills need metadata.internal: true")
            if (fm or {}).get("name") != d.name:
                errors.append(f".claude/skills/{d.name}: name must match folder")

    for w in warnings:
        print(f"warn  {w}")
    for e in errors:
        print(f"error {e}")
    ok = not errors and not (strict and warnings)
    print(f"\n{len(names)} skills · {len(errors)} errors · {len(warnings)} warnings · {'OK' if ok else 'FAILED'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
