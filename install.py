#!/usr/bin/env python3
"""Install the skill. Usage: python install.py claude|codex|cursor|all [--project]"""
import argparse
import pathlib
import shutil

SOURCE = pathlib.Path(__file__).resolve().parent
NAME = "mun-speech-architect"
FOLDERS = {"claude": ".claude", "codex": ".agents", "cursor": ".agents"}


def install(target, base):
    root = base / FOLDERS[target]
    destination = root / "skills" / NAME
    if destination.resolve() != SOURCE:
        shutil.copytree(SOURCE, destination, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".git", ".github", "__pycache__", "run", ".claude", ".agents"))
    if target == "claude":
        (root / "agents").mkdir(parents=True, exist_ok=True)
        for agent in (SOURCE / "agents").glob("mun-*.md"):
            shutil.copy(agent, root / "agents" / agent.name)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=[*FOLDERS, "all"])
    parser.add_argument("--project", action="store_true", help="install into the current folder, not your home")
    args = parser.parse_args()
    base = pathlib.Path.cwd() if args.project else pathlib.Path.home()
    for target in (["claude", "codex"] if args.target == "all" else [args.target]):
        print(f"{target}: {install(target, base)}")


if __name__ == "__main__":
    main()
