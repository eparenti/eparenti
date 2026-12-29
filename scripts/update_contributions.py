#!/usr/bin/env python3
"""Update the profile with contribution counts from both account owners."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ACCOUNTS = {"eparenti": "EPARENTI_CONTRIBUTIONS_TOKEN", "tempo-64": "TEMPO_CONTRIBUTIONS_TOKEN"}
START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"
FIELDS = (
    "totalCommitContributions",
    "totalPullRequestContributions",
    "totalPullRequestReviewContributions",
    "totalIssueContributions",
)
LABELS = ("contributions", "commits", "pull requests", "reviews", "issues")
# Each digit is seven rows of six pixels. The comma is three pixels wide and hangs one row lower.
PIXELS = {
    "0": (0x1E, 0x33, 0x33, 0x33, 0x33, 0x33, 0x1E),
    "1": (0x0C, 0x1C, 0x0C, 0x0C, 0x0C, 0x0C, 0x1E),
    "2": (0x1E, 0x33, 0x03, 0x06, 0x0C, 0x18, 0x3F),
    "3": (0x3F, 0x06, 0x0C, 0x06, 0x03, 0x33, 0x1E),
    "4": (0x06, 0x0E, 0x1E, 0x36, 0x3F, 0x06, 0x06),
    "5": (0x3F, 0x30, 0x3E, 0x03, 0x03, 0x33, 0x1E),
    "6": (0x0E, 0x18, 0x30, 0x3E, 0x33, 0x33, 0x1E),
    "7": (0x3F, 0x03, 0x06, 0x0C, 0x18, 0x18, 0x18),
    "8": (0x1E, 0x33, 0x33, 0x1E, 0x33, 0x33, 0x1E),
    "9": (0x1E, 0x33, 0x33, 0x1F, 0x03, 0x06, 0x1C),
    ",": (0x00, 0x00, 0x00, 0x00, 0x00, 0x03, 0x03, 0x06),
}
# Panel, number and label colors for each GitHub theme.
THEMES = {"light": ("#eff3fb", "#2f55d4", "#53617b"), "dark": ("#161d2b", "#7cc7ff", "#93a1ba")}
PANEL_ALT = re.compile(r'(<img src="img/activity\.svg" alt=")[^"]*(")')
QUERY = """
query {
  viewer {
    login
    contributionsCollection {
      startedAt
      endedAt
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
    }
  }
}
"""


def fetch_counts(account, token):
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "eparenti-profile-contributions",
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            scopes = response.headers.get("X-OAuth-Scopes")
            if scopes is not None and not {"read:user", "user"}.intersection(
                scope.strip() for scope in scopes.split(",")
            ):
                raise ValueError(f"{account}: token needs read:user permission")
            payload = json.load(response)
    except HTTPError as error:
        raise ValueError(f"{account}: GitHub returned HTTP {error.code}") from None
    except (URLError, TimeoutError):
        raise ValueError(f"{account}: could not reach GitHub") from None

    if payload.get("errors"):
        raise ValueError(f"{account}: GitHub returned query errors; keeping the previous count")
    try:
        viewer = payload["data"]["viewer"]
        if viewer["login"] != account:
            raise ValueError(f"{account}: token must belong to this account")
        collection = viewer["contributionsCollection"]
        counts = {field: collection[field] for field in FIELDS}
        counts["total"] = collection["contributionCalendar"]["totalContributions"]
        period = (collection["startedAt"], collection["endedAt"])
        for timestamp in period:
            datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except (KeyError, TypeError):
        raise ValueError(f"{account}: GitHub returned incomplete contribution data") from None
    if any(type(value) is not int or value < 0 for value in counts.values()):
        raise ValueError(f"{account}: GitHub returned invalid contribution counts")
    if counts["total"] < sum(counts[field] for field in FIELDS):
        raise ValueError(f"{account}: contribution counts exceed the calendar total")
    return counts, period


def pixel_text(x, y, text, color):
    """Return an SVG path that draws digits and commas as 3 px blocks."""
    size, path = 3, ""
    for character in text:
        columns = 3 if character == "," else 6
        for row, bits in enumerate(PIXELS[character]):
            for run in re.finditer("1+", f"{bits:0{columns}b}"):
                path += f"M{x + run.start() * size} {y + row * size}h{len(run[0]) * size}v{size}h-{len(run[0]) * size}z"
        x += (columns + 1) * size
    return f'<path fill="{color}" shape-rendering="crispEdges" d="{path}"/>'


def activity_panel(values, *, small=False, theme="light"):
    """Draw the activity panel. The small one is for phones."""
    surface, number, muted = THEMES[theme]
    width, height = (412, 226) if small else (846, 108)
    if small:
        places = [(24, 26), (218, 26), (24, 92), (218, 92), (24, 158)]
    else:
        places = [(40 + index * 160, 30) for index in range(len(LABELS))]
    font = "-apple-system,BlinkMacSystemFont,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="Contribution counts for the last year" font-family="{font}">',
        f'<rect width="{width}" height="{height}" rx="16" fill="{surface}"/>',
    ]
    for (x, y), value, label in zip(places, values, LABELS):
        parts.append(pixel_text(x, y, f"{value:,}", number))
        parts.append(f'<text x="{x}" y="{y + 44}" font-size="15" fill="{muted}">{label}</text>')
    return "".join(parts) + "</svg>\n"


def activity_images(values):
    """Return every version of the panel by file name."""
    return {
        f"activity{'-small' if small else ''}{'-dark' if theme == 'dark' else ''}.svg":
            activity_panel(values, small=small, theme=theme)
        for small in (False, True) for theme in THEMES
    }


def update(readme, today, *, check=False):
    original = readme.read_text()
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("README must contain exactly one pair of contribution markers")
    before, rest = original.split(START)
    previous, after = rest.split(END) if END in rest else (None, None)
    if previous is None:
        raise ValueError("README contribution markers are in the wrong order")

    missing = [name for name in ACCOUNTS.values() if not os.environ.get(name, "").strip()]
    if missing:
        raise ValueError("Missing repository secrets: " + ", ".join(missing))

    results = [fetch_counts(account, os.environ[name].strip()) for account, name in ACCOUNTS.items()]
    if results[0][1] != results[1][1]:
        raise ValueError("The account calendars cover different periods; keeping the previous count")
    counts = [result[0] for result in results]
    totals = {field: sum(account[field] for account in counts) for field in (*FIELDS, "total")}
    paragraph = (
        "<sub>Added up across my two GitHub accounts for the last year. "
        f"Most of it is in private repositories. Counted {today.isoformat()}.</sub>"
    )
    updated = before + START + "\n" + paragraph + "\n" + END + after
    values = [totals["total"], *(totals[field] for field in FIELDS)]
    alt = ", ".join(f"{value:,} {label}" for value, label in zip(values, LABELS))
    updated, panels = PANEL_ALT.subn(lambda match: match[1] + alt + match[2], updated)
    if not check and updated != original:
        if panels:
            images = readme.parent / "img"
            images.mkdir(exist_ok=True)
            for name, source in activity_images(values).items():
                (images / name).write_text(source)
        readme.write_text(updated)
    print(f"{alt}\n{paragraph}")
    return updated != original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Show the new counts without writing it")
    args = parser.parse_args()
    readme = Path(__file__).resolve().parents[1] / "README.md"
    try:
        update(readme, datetime.now(timezone.utc).date(), check=args.check)
    except (ValueError, OSError) as error:
        print(f"Contribution update failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
