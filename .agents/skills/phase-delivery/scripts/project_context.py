#!/usr/bin/env python3
"""List local skill and glossary candidates. Only --init-glossary can create a file."""

import argparse
import json
import os
from pathlib import Path
import re
import sys
import unicodedata


EXCLUDE = {
    ".git", ".hg", ".svn", ".venv", ".tox", ".cache", ".next", "node_modules",
    "dist", "build", "target", "vendor", "venv", "__pycache__", ".gradle",
    ".agents", ".claude", ".codex",
}
GLOSSARY_NAMES = {
    "glossary", "domain-glossary", "project-glossary", "terminology",
    "domain-terms", "المصطلحات", "قاموس-المصطلحات", "مسرد-المصطلحات",
}
SUFFIXES = {"", ".md", ".mdx", ".txt", ".rst", ".adoc", ".yml", ".yaml", ".json", ".csv"}
SKILL_ROOTS = (".agents/skills", ".claude/skills", ".codex/skills")


def normalize(name):
    return "-".join(unicodedata.normalize("NFKC", name).casefold().replace("_", " ").split())


def glossaries(root):
    """Search for conventional vocabulary files, including untracked files."""
    candidates = []

    def fail(error):
        raise error

    for base, dirs, files in os.walk(root, onerror=fail, followlinks=False):
        parent = Path(base)
        dirs[:] = [d for d in dirs if d not in EXCLUDE and not (parent / d / ".git").exists()]
        for name in files + dirs:
            path = parent / name
            if path.suffix.lower() in SUFFIXES and normalize(path.stem) in GLOSSARY_NAMES:
                candidates.append(path.relative_to(root).as_posix())
    return sorted(candidates)


def invocation_hint(skill):
    """A hint for the calling agent. The host determines what can be invoked."""
    try:
        with skill.open(encoding="utf-8-sig") as f:
            header = f.read(8192).split("---", 2)
        if len(header) != 3 or header[0].strip():
            return "inspect"
        manual = re.search(r"""(?im)^disable-model-invocation\s*:\s*['"]?true\b""", header[1])
        config = skill.parent / "agents" / "openai.yaml"
        if config.is_file():
            with config.open(encoding="utf-8-sig") as f:
                manual = manual or re.search(
                    r"""(?im)^\s*allow_implicit_invocation\s*:\s*['"]?false\b""", f.read(8192)
                )
        return "explicit-only" if manual else "inspect"
    except (OSError, UnicodeError):
        return "unreadable"


def candidates(root, include_personal):
    seen = set()
    for scope, base in [("project", root), ("personal", Path.home())]:
        if scope == "personal" and not include_personal:
            continue
        for relative in SKILL_ROOTS:
            folder = base / relative
            if not folder.is_dir():
                continue
            for child in sorted(folder.iterdir()):
                skill = child / "SKILL.md"
                if child.name.startswith(".") or not skill.is_file() or skill.resolve() in seen:
                    continue
                seen.add(skill.resolve())
                yield dict(name=child.name, scope=scope, path=str(skill), hint=invocation_hint(skill))


def initial_text(terms):
    lines = ["# Glossary", "", "Shared terms used in this project.", ""]
    seen = set()
    for name, meaning in terms:
        name, meaning = name.strip(), meaning.strip()
        if not name or not meaning or any(c in name + meaning for c in "\r\n\x00"):
            raise ValueError("Each term and definition must be nonempty single lines.")
        if normalize(name) in seen:
            raise ValueError("Repeated term. Resolve the definitions before creating the glossary.")
        seen.add(normalize(name))
        lines.extend(["## " + name, "", meaning, ""])
    return "\n".join(lines)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path, help="confirmed project root")
    cli.add_argument("--personal", action="store_true", help="also inspect local personal skill metadata")
    cli.add_argument("--init-glossary", action="store_true", help="create a missing root GLOSSARY.md")
    cli.add_argument("--term", nargs=2, action="append", default=[], metavar=("TERM", "DEFINITION"),
                     help="seed a new glossary with a confirmed definition, repeat as needed")
    args = cli.parse_args()
    if args.term and not args.init_glossary:
        cli.error("--term is only valid with --init-glossary")
    root = args.root.resolve(strict=True)
    if not root.is_dir() or root == root.parent:
        cli.error("Provide the project directory, not a file or filesystem root.")
    found = glossaries(root)
    result = dict(glossaries=found, skills=list(candidates(root, args.personal)), created=False)
    if args.init_glossary and not found:
        text = initial_text(args.term)
        target = root / "GLOSSARY.md"
        with target.open("x", encoding="utf-8", newline="\n") as output:
            output.write(text)
        result.update(glossaries=[target.name], created=True)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError, ValueError) as exc:
        print("Context check failed.", exc, file=sys.stderr)
        sys.exit(2)
