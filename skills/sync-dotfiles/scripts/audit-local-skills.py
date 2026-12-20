#!/usr/bin/env python3
"""Classify installed skills without changing the checkout or local state."""

import argparse
import fnmatch
import os
from pathlib import Path
import re
import subprocess
import tomllib


ROOTS = (".agents/skills", ".claude/skills", ".codex/skills")


def expand_braces(pattern):
    match = re.search(r"\{([^{}]+)\}", pattern)
    if not match:
        yield pattern
        return
    for value in match[1].split(","):
        yield from expand_braces(pattern[:match.start()] + value + pattern[match.end():])


def ignore_patterns(repo, home):
    for path in (repo / ".chezmoiignore", home / ".config/chezmoi/ignore.local"):
        if not path.is_file():
            continue
        for raw in path.read_text().splitlines():
            line = re.sub(r"(^|\s)#.*$", "", raw).strip().rstrip("/")
            if line and "{{" not in line and "}}" not in line:
                yield from expand_braces(line)


def ignored(path, patterns):
    result = False
    for pattern in patterns:
        glob = pattern.removeprefix("!")
        if any(fnmatch.fnmatchcase(str(p), glob) for p in (path, *path.parents)):
            result = not pattern.startswith("!")
    return result


def manifest_targets(repo):
    manifest = repo / "dot_agents/dot_public-skill-manifest.toml"
    if not manifest.is_file():
        return {}
    targets = {}
    for package in tomllib.loads(manifest.read_text())["packages"]:
        agents = set(package.get("install_agents", ["opencode"]))
        for name in package["skills"]:
            root = ".codex/skills" if agents == {"codex"} else ".agents/skills"
            targets[Path(root) / name] = package["source"]
            if "claude-code" in agents:
                targets[Path(".claude/skills") / name] = package["source"]
    return targets


def classify(home, repo):
    declared = manifest_targets(repo)
    patterns = list(ignore_patterns(repo, home))
    for root in ROOTS:
        for entry in sorted((home / root).glob("*")):
            if entry.name.startswith(".") or not (entry.is_symlink() or entry.is_dir()):
                continue
            path = entry.relative_to(home)
            source = repo / ("dot_" + root[1:]) / entry.name
            if entry.is_symlink() and not entry.is_dir():
                yield path, None
            elif path in declared:
                yield path, declared[path]
            elif source.exists() or source.with_name("symlink_" + entry.name).exists():
                yield path, "chezmoi source"
            elif (entry.is_symlink() and (entry / "SKILL.md").is_file()
                  and not any(entry.resolve().is_relative_to((home / r).resolve()) for r in ROOTS)):
                yield path, "external installer link"
            elif ignored(path, patterns):
                yield path, "ignored"
            else:
                yield path, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, help="chezmoi source directory")
    parser.add_argument("--all", action="store_true", help="also list classified skills")
    args = parser.parse_args()
    repo = args.repo or os.environ.get("CHEZMOI_SOURCE_DIR")
    if not repo and (Path.cwd() / ".chezmoiignore").is_file():
        repo = Path.cwd()
    if not repo:
        repo = subprocess.check_output(["chezmoi", "source-path"], text=True).strip()
    repo = Path(repo).expanduser()
    if not (repo / ".chezmoiignore").exists() and not (repo / "dot_agents").is_dir():
        parser.error("expected a chezmoi checkout")
    entries = list(classify(Path.home(), repo))
    review = [path for path, owner in entries if owner is None]
    print("Review these local skills:" if review else "No unclassified local skills found.")
    for path in review:
        print(f"- {path}")
    if args.all:
        for path, owner in entries:
            if owner:
                print(f"- {path}: {owner}")


if __name__ == "__main__":
    main()
