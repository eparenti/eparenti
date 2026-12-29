#!/usr/bin/env python3
"""Show the latest published release in each project row of the profile."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


API = "https://api.github.com/repos/"
ATTEMPTS = 3
WORKERS = 4
ROW = re.compile(r"^\| \[[^\]]+\]\(https://github\.com/([\w.-]+/[\w.-]+)\)<br>")
TAG = re.compile(r"v?\d+(?:\.\d+){1,3}")
RELEASE = re.compile(r"\*\*\[(\S+) released\]\(https://github\.com/[^)]+/releases/tag/[^)]+\)\*\*")
STATE = 4  # cells are: empty, project, problem, solution, state, more, empty


def get(path):
    """Return the JSON for a repository path, or None when GitHub answers 404."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "eparenti-profile-releases"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urlopen(Request(API + path, headers=headers), timeout=20) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code == 404:
                return None
            if error.code < 500 or attempt == ATTEMPTS:
                raise ValueError(f"GitHub returned HTTP {error.code}") from None
        except (URLError, TimeoutError, ConnectionError):
            if attempt == ATTEMPTS:
                raise ValueError("could not reach GitHub") from None
        time.sleep(attempt)


def latest_tag(repo):
    """Return the latest stable release tag, or None when there is no release."""
    release = get(f"{repo}/releases/latest")
    if release is None:
        if get(repo) is None:
            raise ValueError("the page links to this repository, but visitors cannot open it")
        return None
    tag = release.get("tag_name")
    if not isinstance(tag, str) or not TAG.fullmatch(tag):
        raise ValueError(f"unexpected release tag {tag!r}")
    return tag


def update_row(row, repo):
    cells = row.split("|")
    if len(cells) != 7:
        raise ValueError("the project row does not have five cells")
    shown = RELEASE.search(cells[STATE])
    tag = latest_tag(repo)
    if tag is None:
        if shown:
            raise ValueError(f"the page shows {shown[1]}, but GitHub lists no release")
        return row

    label = f"**[{tag} released](https://github.com/{repo}/releases/tag/{tag})**"
    if shown:
        cells[STATE] = cells[STATE].replace(shown[0], label)
    else:
        cells[STATE] = f" {label}<br>{cells[STATE].strip()} "

    # Links to documents at an older release tag move to the new tag.
    documents = re.compile(rf"(https://github\.com/{re.escape(repo)}/blob/)({TAG.pattern})/([^)#\s]+)")

    def move(match):
        if match[2] == tag:
            return match[0]
        if get(f"{repo}/contents/{quote(match[3])}?ref={tag}") is None:
            raise ValueError(f"{match[3]} does not exist in {tag}")
        return f"{match[1]}{tag}/{match[3]}"

    return documents.sub(move, "|".join(cells))


def update(readme, *, check=False):
    """Update every project row. Return whether it changed, and any problems."""
    original = readme.read_text()
    lines = original.split("\n")
    problems = []
    projects = [(number, match[1]) for number, line in enumerate(lines) if (match := ROW.match(line))]
    if not projects:
        raise ValueError("README has no project rows")
    with ThreadPoolExecutor(WORKERS) as pool:
        rows = [(number, repo, pool.submit(update_row, lines[number], repo)) for number, repo in projects]
    for number, repo, row in rows:
        try:
            new = row.result()
        except ValueError as error:
            problems.append(f"{repo}: {error}")
            continue
        if new != lines[number]:
            lines[number] = new
            print(f"{repo}: release details changed")
    updated = "\n".join(lines)
    if not check and updated != original:
        readme.write_text(updated)
    return updated != original, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report changes without writing them")
    args = parser.parse_args()
    readme = Path(__file__).resolve().parents[1] / "README.md"
    try:
        changed, problems = update(readme, check=args.check)
    except (ValueError, OSError) as error:
        print(f"Release update failed: {error}", file=sys.stderr)
        return 1
    if not changed:
        print("No release changes")
    for problem in problems:
        print(f"Row left unchanged. {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
