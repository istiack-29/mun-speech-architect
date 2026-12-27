#!/usr/bin/env python3
"""Draw assets/stars.svg from this repo's star dates. Needs GITHUB_TOKEN and GITHUB_REPOSITORY."""
import datetime as dt
import json
import os
import pathlib
import urllib.request


def fetch(repo, token):
    dates, page = [], 1
    while True:
        request = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/stargazers?per_page=100&page={page}",
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github.star+json"})
        with urllib.request.urlopen(request) as response:
            batch = json.load(response)
        dates += [dt.date.fromisoformat(item["starred_at"][:10]) for item in batch]
        if len(batch) < 100:
            return sorted(dates)
        page += 1


def draw(dates, today):
    start = dates[0] - dt.timedelta(days=1) if dates else today - dt.timedelta(days=1)
    span = max((today - start).days, 1)
    top = max(len(dates), 1)
    x = lambda day: 50 + 520 * (day - start).days / span
    y = lambda count: 250 - 190 * count / top
    path = f"M50 {y(0):.1f}"
    for count, day in enumerate(dates, 1):
        path += f" H{x(day):.1f} V{y(count):.1f}"
    path += " H570"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 290" font-family="sans-serif" font-size="13">'
            f'<rect width="600" height="290" rx="12" fill="#0E2A47"/>'
            f'<text x="50" y="36" fill="#fff" font-size="18">Stars: {len(dates)}</text>'
            f'<path d="M50 60V250H570" fill="none" stroke="#5A708C"/>'
            f'<path d="{path}" fill="none" stroke="#D4AF5A" stroke-width="3"/>'
            f'<g fill="#B8C4D4"><text x="42" y="64" text-anchor="end">{top}</text>'
            f'<text x="50" y="272">{start}</text><text x="570" y="272" text-anchor="end">{today}</text></g></svg>\n')


if __name__ == "__main__":
    stars = fetch(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"])
    pathlib.Path("assets/stars.svg").write_text(draw(stars, dt.date.today()), encoding="utf-8")
