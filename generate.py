#!/usr/bin/env python3
"""Generate light/dark contribution-graph SVGs from the GitHub GraphQL API.

Usage (local):
    gh api graphql -f query="$(sed -n '/^QUERY/,/^GRAPHQL$/p' generate.py)" ...
    # simpler: this script calls `gh` itself when GH_TOKEN is absent

Usage (GitHub Actions): set GH_TOKEN to ${{ secrets.GITHUB_TOKEN }}.

Notes
- With a `repo`-scoped token the calendar includes private activity.
  With the Actions GITHUB_TOKEN (no `repo` scope) it contains public
  contributions only. The script labels whatever it is given.
- The SVG is drawn with explicit fills. `prefers-color-scheme` inside an SVG
  does NOT work on GitHub (images load through <img>, which isolates media
  queries), so two files are emitted and README picks one with <picture>.
"""
import datetime
import json
import os
import subprocess
import sys

USER = os.environ.get("GH_USER", "jf200s")
OUT_LIGHT = "contributions.svg"
OUT_DARK = "contributions-dark.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

# GitHub's own contribution palette.
LIGHT = ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]
DARK = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
TEXT_LIGHT = "#59636e"
TEXT_DARK = "#9198a1"

CELL, GAP = 11, 3
STEP = CELL + GAP
LEFT, TOP = 28, 20


def fetch():
    """Query GraphQL through `gh`, which reads GH_TOKEN / keyring auth."""
    args = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-F", f"login={USER}"]
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"gh api graphql failed:\n{proc.stderr}")
    payload = json.loads(proc.stdout)
    if "errors" in payload:
        sys.exit(f"GraphQL errors: {json.dumps(payload['errors'], ensure_ascii=False)}")
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def level(n):
    """Bucket a daily count into GitHub's five intensity levels."""
    if n == 0:
        return 0
    if n <= 3:
        return 1
    if n <= 8:
        return 2
    if n <= 20:
        return 3
    return 4


def build(cal, palette, text_color):
    weeks = cal["weeks"]
    width = LEFT + len(weeks) * STEP + 8
    height = TOP + 7 * STEP + 26

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="GitHub contribution graph for {USER}">',
        f'<style>.t{{fill:{text_color};font:9px -apple-system,BlinkMacSystemFont,'
        f'"Segoe UI",Helvetica,Arial,sans-serif}}</style>',
    ]

    # Weekday labels: GitHub shows Mon/Wed/Fri only.
    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text class="t" x="0" y="{TOP + row * STEP + CELL - 2}">{label}</text>')

    # Month labels: emit when a week contains an early day of an unseen month.
    seen = set()
    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            if date.day <= 7 and (date.year, date.month) not in seen:
                seen.add((date.year, date.month))
                out.append(
                    f'<text class="t" x="{LEFT + wi * STEP}" y="12">{date.strftime("%b")}</text>'
                )
                break

    # One cell per day; Sunday is row 0.
    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            count = day["contributionCount"]
            plural = "" if count == 1 else "s"
            out.append(
                f'<rect fill="{palette[level(count)]}" x="{LEFT + wi * STEP}" '
                f'y="{TOP + row * STEP}" width="{CELL}" height="{CELL}" rx="2" ry="2">'
                f"<title>{date.isoformat()}: {count} contribution{plural}</title></rect>"
            )

    # Legend.
    lx, ly = width - 110, height - 10
    out.append(f'<text class="t" x="{lx}" y="{ly}">Less</text>')
    for i in range(5):
        out.append(
            f'<rect fill="{palette[i]}" x="{lx + 28 + i * (CELL + 2)}" y="{ly - 9}" '
            f'width="{CELL}" height="{CELL}" rx="2" ry="2"/>'
        )
    out.append(f'<text class="t" x="{lx + 28 + 5 * (CELL + 2) + 4}" y="{ly}">More</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    cal = fetch()
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    nonzero = sum(1 for d in days if d["contributionCount"] > 0)
    total = cal["totalContributions"]
    per_day = sum(d["contributionCount"] for d in days)

    for path, palette, color in (
        (OUT_LIGHT, LIGHT, TEXT_LIGHT),
        (OUT_DARK, DARK, TEXT_DARK),
    ):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(build(cal, palette, color) + "\n")

    print(f"user={USER} days={len(days)} total={total} per_day_sum={per_day} active_days={nonzero}")
    print(f"wrote {OUT_LIGHT}, {OUT_DARK}")


if __name__ == "__main__":
    main()
