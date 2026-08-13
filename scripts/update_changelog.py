#!/usr/bin/env python3
import subprocess
import datetime
import os
import sys


def get_staged_files():
    try:
        out = subprocess.check_output(["git", "diff", "--cached", "--name-only"], text=True)
        return [l for l in out.splitlines() if l.strip()]
    except subprocess.CalledProcessError:
        return []


if __name__ == '__main__':
    files = get_staged_files()
    if not files:
        sys.exit(0)

    try:
        repo_root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    except subprocess.CalledProcessError:
        repo_root = os.getcwd()

    changelog_path = os.path.join(repo_root, 'dernier_action.md')
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    entry_lines = []
    entry_lines.append(f"{now} - Modifications (automatique)")
    entry_lines.append("")
    for f in files:
        entry_lines.append(f"- {f}")
    entry_lines.append("")

    # Ensure changelog exists
    os.makedirs(os.path.dirname(changelog_path), exist_ok=True)
    with open(changelog_path, 'a', encoding='utf-8') as fh:
        fh.write('\n'.join(entry_lines) + '\n')

    # Stage the changelog so it's included in the commit
    try:
        subprocess.check_call(["git", "add", "dernier_action.md"])
    except subprocess.CalledProcessError:
        print("Failed to stage dernier_action.md", file=sys.stderr)
        sys.exit(1)

    print("dernier_action.md updated and staged.")
