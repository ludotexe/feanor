#!/usr/bin/env python3
"""Deterministic checks for a skill folder or an agent file. Standard library only.

Usage: python check.py <skill-folder | agent-file.md> [--others <folder-with-skills>]
Exit code 1 when any ERROR is found.
"""
import argparse
import re
import sys
from pathlib import Path

NAME_MAX = 64           # Agent Skills name limit
DESC_MAX = 1024         # Agent Skills description limit
BODY_MAX = 500          # vendor ceiling for SKILL.md lines
BODY_AIM = 150          # house target (heuristic)
AGENT_BODY_MAX = 60     # house limit for agent instructions (heuristic)
DESC_APP = 200          # limit for skills uploaded to Claude apps
WRITE_TOOLS = ("Write", "Edit", "NotebookEdit", "Bash", "PowerShell")
TOC_FROM = 100          # reference length that needs a contents section
ITEMS_WARN = 60         # list items in SKILL.md; heuristic proxy for instruction load
OVERLAP_WARN = 0.30     # Jaccard of description words; heuristic

SECRET = re.compile(
    r"(?i)(password|passwd|senha|api[_-]?key|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-!@#$%^&*]{8,}"
    r"|bearer\s+[A-Za-z0-9._\-]{20,}|sk-[A-Za-z0-9]{20,}"
)
STOP = set("a an and any are as at be by for from has in is it its not of on or that the this "
           "to use used user users when with wants want skill skills bot bots".split())


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
    if not match:
        return None, text
    fields, key = {}, None
    for line in match.group(1).splitlines():
        pair = re.match(r"([A-Za-z_-]+):\s*(.*)", line)
        if pair:
            key = pair.group(1)
            fields[key] = pair.group(2).strip().strip("\"'").lstrip(">|-").strip()
        elif key and line.startswith((" ", "\t", "- ")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields, match.group(2)


def words(text):
    return {w for w in re.findall(r"[a-zà-ÿ0-9]+", text.lower()) if w not in STOP and len(w) > 2}


def lint(folder, others=None):
    errors, warnings = [], []
    main = folder / "SKILL.md"
    if not main.is_file():
        return ["SKILL.md not found in %s" % folder], []
    text = main.read_text(encoding="utf-8")
    meta, body = frontmatter(text)
    if meta is None:
        return ["SKILL.md has no frontmatter block"], []
    name, desc = meta.get("name", ""), meta.get("description", "")

    if not re.fullmatch(r"[a-z0-9-]{1,%d}" % NAME_MAX, name):
        errors.append("name '%s' must be lowercase letters, digits, hyphens, max %d" % (name, NAME_MAX))
    if "claude" in name or "anthropic" in name:
        errors.append("name uses a reserved word")
    if name != folder.resolve().name:
        warnings.append("name '%s' differs from folder '%s'" % (name, folder.resolve().name))
    if not desc:
        errors.append("description is missing")
    if len(desc) > DESC_MAX:
        errors.append("description has %d characters; max %d" % (len(desc), DESC_MAX))
    if DESC_APP < len(desc) <= DESC_MAX:
        warnings.append("description has %d characters; Claude apps allow %d" % (len(desc), DESC_APP))
    if re.search(r"[<>]", desc):
        errors.append("description contains angle brackets or an unfilled placeholder")
    if re.match(r"(?i)(i|you)\b", desc):
        warnings.append("write the description in third person")
    if not re.search(r"(?i)\bwhen(ever)?\b", desc):
        warnings.append("description does not say when to use the skill")

    lines = body.count("\n") + 1
    if lines > BODY_MAX:
        errors.append("SKILL.md body has %d lines; max %d" % (lines, BODY_MAX))
    elif lines > BODY_AIM:
        warnings.append("SKILL.md body has %d lines; target %d" % (lines, BODY_AIM))
    items = len(re.findall(r"(?m)^\s*(?:[-*]|\d+\.)\s", body))
    if items > ITEMS_WARN:
        warnings.append("%d list items; consider fewer instructions" % items)
    if not re.search(r"(?i)language", body):
        warnings.append("no language rule found")
    if not re.search(r"(?i)verif|check|test", body):
        errors.append("no verification step found")
    if re.search(r"(?i)you are (a|an) .{0,40}(expert|world-class|senior)", body):
        warnings.append("expert persona found; describe the task and done criteria instead")
    shouting = len(re.findall(r"\b(MUST|NEVER|ALWAYS)\b", body))
    if shouting > 3:
        warnings.append("%d capitalized imperatives; explain reasons instead" % shouting)

    for ref in sorted(set(re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", body))
                      | set(re.findall(r"(?:python3?\s+)(scripts/[\w./-]+)", body))):
        if not (folder / ref).is_file():
            errors.append("referenced file is missing: %s" % ref)
    refs = folder / "references"
    for ref in sorted(refs.glob("*.md")) if refs.is_dir() else []:
        content = ref.read_text(encoding="utf-8")
        if content.count("\n") > TOC_FROM and "## Contents" not in content:
            warnings.append("%s needs a '## Contents' section" % ref.name)
        if re.search(r"`references/[\w./-]+`|\]\(references/", content):
            warnings.append("%s links to another reference; keep one level" % ref.name)

    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh"}:
            if SECRET.search(path.read_text(encoding="utf-8", errors="ignore")):
                errors.append("possible credential in %s" % path.relative_to(folder))

    if others:
        mine = words(desc)
        for other in sorted(others.rglob("SKILL.md")):
            if other.resolve() == main.resolve():
                continue
            other_meta, _ = frontmatter(other.read_text(encoding="utf-8", errors="ignore"))
            if not other_meta or other_meta.get("name") == name:
                continue
            theirs = words(other_meta.get("description", ""))
            score = len(mine & theirs) / max(1, len(mine | theirs))
            if score >= OVERLAP_WARN:
                warnings.append("description overlaps '%s' (%.2f)" % (other_meta.get("name"), score))
    return errors, warnings


def lint_agent(path):
    errors, warnings = [], []
    text = path.read_text(encoding="utf-8")
    meta, body = frontmatter(text)
    if meta is None:
        return ["%s has no frontmatter block" % path.name], []
    name, tools = meta.get("name", ""), meta.get("tools", "")
    if not re.fullmatch(r"[a-z0-9-]{1,%d}" % NAME_MAX, name):
        errors.append("name '%s' must be lowercase letters, digits, hyphens" % name)
    if not meta.get("description"):
        errors.append("description is missing")
    if not tools:
        errors.append("tools line is missing or empty: the agent would inherit every tool")
    elif "*" in tools:
        errors.append("tools must be listed one by one")
    else:
        risky = [t for t in WRITE_TOOLS if re.search(r"\b%s\b" % t, tools)]
        if risky:
            warnings.append("can change things (%s): justify it on the card" % ", ".join(risky))
    if not meta.get("model"):
        warnings.append("no model set")
    if not meta.get("maxTurns"):
        warnings.append("no maxTurns limit set")
    lines = len(body.strip().splitlines())
    if lines > AGENT_BODY_MAX:
        errors.append("instructions have %d lines; max %d" % (lines, AGENT_BODY_MAX))
    if not re.search(r"(?i)done when|done means", body):
        errors.append("no 'done when' condition")
    if not re.search(r"(?i)verif|check|test", body):
        errors.append("no verification step found")
    if not re.search(r"(?i)language", body):
        warnings.append("no language rule found")
    if re.search(r"<[A-Za-z][^>\n]{2,}>", text):
        errors.append("unfilled placeholder found")
    if SECRET.search(text):
        errors.append("possible credential in %s" % path.name)
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--others", type=Path)
    args = parser.parse_args()
    if args.target.is_file() and args.target.name != "SKILL.md":
        errors, warnings = lint_agent(args.target)
    else:
        folder = args.target.parent if args.target.is_file() else args.target
        errors, warnings = lint(folder, args.others)
    for item in errors:
        print("ERROR  ", item)
    for item in warnings:
        print("WARNING", item)
    print("%d error(s), %d warning(s)" % (len(errors), len(warnings)))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
