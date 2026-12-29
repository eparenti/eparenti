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
# Each digit is seven rows of five pixels.
PIXELS = {
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    "3": (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    ",": (0x00, 0x00, 0x00, 0x00, 0x0C, 0x04, 0x08),
}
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


def pixel_text(x, y, text):
    """Return an SVG path that draws digits and commas as 3 px blocks."""
    size, path = 3, ""
    for index, character in enumerate(text):
        for row, bits in enumerate(PIXELS[character]):
            for run in re.finditer("1+", f"{bits:05b}"):
                left = x + (index * 6 + run.start()) * size
                width = len(run[0]) * size
                path += f"M{left} {y + row * size}h{width}v{size}h-{width}z"
    return f'<path fill="#eef2f6" shape-rendering="crispEdges" d="{path}"/>'


def activity_panel(values, *, small=False):
    """Draw the activity panel shown above the paragraph. The small one is for phones."""
    width, height = (412, 226) if small else (846, 92)
    if small:
        places = [(24, 24), (218, 24), (24, 92), (218, 92), (24, 160)]
    else:
        places = [(40 + index * 162, 25) for index in range(len(LABELS))]
    label_drop = 42 if small else 45
    font = "-apple-system,BlinkMacSystemFont,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="Contribution counts for the last year" font-family="{font}">',
        '<path shape-rendering="crispEdges" fill="#0b1016" stroke="#2b3643" stroke-width="2" '
        f'd="M8 1H{width - 8}V4H{width - 4}V8H{width - 1}V{height - 8}H{width - 4}V{height - 4}H{width - 8}'
        f'V{height - 1}H8V{height - 4}H4V{height - 8}H1V8H4V4H8Z"/>',
    ]
    for (x, y), value, label in zip(places, values, LABELS):
        parts.append(pixel_text(x, y, f"{value:,}"))
        parts.append(f'<text x="{x}" y="{y + label_drop}" font-size="15" fill="#c3ccd5">{label}</text>')
    return "".join(parts) + "</svg>\n"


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
        f"{totals['total']:,} GitHub contributions in the last year across my two accounts "
        f"(including {totals['totalCommitContributions']:,} commits, "
        f"{totals['totalPullRequestContributions']:,} pull requests, "
        f"{totals['totalPullRequestReviewContributions']:,} reviews, "
        f"{totals['totalIssueContributions']:,} issues), most of them in private repositories. "
        f"Counted {today.isoformat()}."
    )
    updated = before + START + "\n" + paragraph + "\n" + END + after
    values = [totals["total"], *(totals[field] for field in FIELDS)]
    alt = ", ".join(f"{value:,} {label}" for value, label in zip(values, LABELS))
    updated, panels = PANEL_ALT.subn(lambda match: match[1] + alt + match[2], updated)
    if not check and updated != original:
        if panels:
            images = readme.parent / "img"
            images.mkdir(exist_ok=True)
            (images / "activity.svg").write_text(activity_panel(values))
            (images / "activity-small.svg").write_text(activity_panel(values, small=True))
        readme.write_text(updated)
    print(paragraph)
    return updated != original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Show the new paragraph without writing it")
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
