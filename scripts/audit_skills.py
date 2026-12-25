#!/usr/bin/env python3
"""Static quality checks for the direct Agent Skills collection.

Standard-library only. This is a consistency gate, not a security proof.
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
INDEX = ROOT / "SKILL_INDEX.md"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")
TOP_LEVEL_RE = re.compile(r"^[A-Za-z0-9_-]+\s*:")

def parse_frontmatter(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return "", "", ["missing YAML frontmatter opening delimiter"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return "", "", ["missing YAML frontmatter closing delimiter"]
    front = lines[1:end]
    name = ""
    description = ""
    errors = []
    for i, line in enumerate(front):
        match = re.match(r"^name:\s*(.*?)\s*$", line)
        if match:
            name = match.group(1).strip().strip("'\\\"")
        match = re.match(r"^description:\s*(.*?)\s*$", line)
        if match:
            raw = match.group(1).strip()
            if raw not in {"", ">", "|", ">-", "|-"}:
                description = raw.strip("'\\\"")
            else:
                block = []
                for candidate in front[i + 1:]:
                    if candidate and not candidate[0].isspace() and TOP_LEVEL_RE.match(candidate):
                        break
                    if candidate.strip():
                        block.append(candidate.strip())
                description = " ".join(block)
            break
    if not name:
        errors.append("missing or empty name")
    if not description:
        errors.append("missing or empty description")
    if len(description) > 1024:
        errors.append(f"description exceeds 1024 characters ({len(description)})")
    if len(name) > 64:
        errors.append(f"name exceeds 64 characters ({len(name)})")
    if name and not NAME_RE.fullmatch(name):
        errors.append(f"name is not spec-compliant: {name!r}")
    return name, description, errors

def check_local_links(skill_dir: Path, md_path: Path):
    errors = []
    gaps = []
    body = md_path.read_text(encoding="utf-8")
    for raw in LINK_RE.findall(body):
        target = raw.split("#", 1)[0].strip().strip("<>")
        if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        first = target.split("/", 1)[0]
        if first not in {"references", "scripts", "assets"}:
            continue
        candidate = (md_path.parent / target).resolve()
        try:
            candidate.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"{md_path.relative_to(ROOT)}: link escapes skill directory: {raw}")
            continue
        if not candidate.exists():
            gaps.append(f"{md_path.relative_to(ROOT)}: missing local companion resource: {raw}")
    return errors, gaps

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict-index", action="store_true")
    args = parser.parse_args()
    if not SKILLS.is_dir():
        print("ERROR: skills directory is missing", file=sys.stderr)
        return 2
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    names = {}
    errors = []
    warnings = []
    resource_gaps = {}
    for folder in folders:
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{folder.name}: missing SKILL.md")
            continue
        if not (folder / "SOURCE.md").is_file():
            errors.append(f"{folder.name}: missing SOURCE.md")
        name, description, front_errors = parse_frontmatter(skill_file)
        errors.extend(f"{folder.name}: {item}" for item in front_errors)
        if name and name != folder.name:
            errors.append(f"{folder.name}: frontmatter name is {name!r}")
        if name:
            if name in names:
                errors.append(f"duplicate name {name!r}: {names[name]} and {folder.name}")
            names[name] = folder.name
        if len(skill_file.read_text(encoding="utf-8").splitlines()) > 500:
            warnings.append(f"{folder.name}: SKILL.md exceeds the 500-line guideline")
        for md_path in folder.rglob("*.md"):
            link_errors, link_gaps = check_local_links(folder, md_path)
            errors.extend(link_errors)
            if link_gaps:
                resource_gaps.setdefault(folder.name, []).extend(link_gaps)
    for skill_name, gaps in sorted(resource_gaps.items()):
        warnings.append(f"{skill_name}: {len(gaps)} companion resource link(s) not mirrored locally; consult its SOURCE.md and pinned upstream tree")
    if args.strict_index:
        if not INDEX.is_file():
            errors.append("SKILL_INDEX.md is missing")
        else:
            index_text = INDEX.read_text(encoding="utf-8")
            indexed = set(re.findall(r"\]\(skills/([^/]+)/SKILL\.md\)", index_text))
            actual = {p.name for p in folders if (p / "SKILL.md").is_file()}
            if actual - indexed:
                errors.append("SKILL_INDEX.md missing: " + ", ".join(sorted(actual - indexed)))
            if indexed - actual:
                errors.append("SKILL_INDEX.md stale: " + ", ".join(sorted(indexed - actual)))
    print(f"Direct folders: {len(folders)} | unique names: {len(names)} | errors: {len(errors)} | warnings: {len(warnings)}")
    print(f"Skills with unmirrored companion resources: {len(resource_gaps)} | unresolved resource links: {sum(len(v) for v in resource_gaps.values())}")
    for warning in warnings:
        print("WARNING:", warning)
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    if errors:
        return 1
    print("Skill structure and provenance checks passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
