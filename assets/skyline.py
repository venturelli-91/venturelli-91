"""Draws the contribution skyline from the GitHub GraphQL response on stdin. See .github/workflows/skyline.yml"""
import json
import sys
from datetime import date

from build import PALE, plate, rays, stepped, svg, text

A, B, TOP = 16.5, 5, 150  # half tile width, half tile height, tallest bar
X0, Y0 = 165, 175
FACES = [("#2B2415", "#1D1911", "#15130F"), ("#8A6414", "#5E430C", "#3F2D08"), ("#B8860B", "#80600F", "#573F0A"),
         ("#D4AF37", "#987420", "#6B4F12"), ("#FFE9A0", "#CDA435", "#8F6C1B")]


def stats(days):
    best = streak = longest = 0
    for _, count in days:
        streak = streak + 1 if count else 0
        longest, best = max(longest, streak), max(best, count)
    return sum(c for _, c in days), longest, best


def bar(week, day, count, peak):
    x, y = X0 + (week - day) * A, Y0 + (week + day) * B
    ratio = count / peak if peak else 0
    height = 3 + TOP * ratio ** .6 if count else 3
    top, left, right = FACES[min(4, 1 + int(ratio ** .6 * 4)) if count else 0]
    t = y - height
    a, b = A - 1, B - .3
    roof = f"M{x:.1f} {t-b:.1f}L{x+a:.1f} {t:.1f}L{x:.1f} {t+b:.1f}L{x-a:.1f} {t:.1f}Z"
    return (f'<path d="M{x-a:.1f} {t:.1f}L{x:.1f} {t+b:.1f}V{y+b:.1f}L{x-a:.1f} {y:.1f}Z" fill="{left}"/>'
            f'<path d="M{x+a:.1f} {t:.1f}L{x:.1f} {t+b:.1f}V{y+b:.1f}L{x+a:.1f} {y:.1f}Z" fill="{right}"/>'
            f'<path d="{roof}" fill="{top}"/>'), roof if count else ""


def skyline(weeks):
    days = [d for week in weeks for d in week]
    total, longest, best = stats(days)
    body = ""
    for w, week in enumerate(weeks):
        roofs = ""
        for iso, count in week:
            shape, roof = bar(w, (date.fromisoformat(iso).weekday() + 1) % 7, count, best)
            body, roofs = body + shape, roofs + roof
        if roofs:
            body += f'<path class="wave" style="animation-delay:{w*.07-8:.2f}s" d="{roofs}" fill="#FFFDF0"/>'
    css = ('<style>.wave{opacity:0;animation:wave 8s linear infinite}@keyframes wave{0%,14%,100%{opacity:0}7%{opacity:.9}}'
           '@media (prefers-reduced-motion:reduce){.wave{animation:none}}</style>')
    figures = [(850, 150, f"{total:,}", "contributions in the last year", 84), (205, 430, str(longest), "day best streak", 62),
               (430, 500, str(best), "in a single day", 62)]
    labels = "".join(text(x, y, v, size, weight=800) + text(x, y + 38, label, 26, PALE, 600, 1)
                     for x, y, v, label, size in figures)
    defs = f'<clipPath id="s"><path d="{stepped(4, 4, 1192, 592, 18)}"/></clipPath>'
    svg("skyline", 1200, 600, f"{total:,} GitHub contributions in the last year",
        css + plate(4, 4, 1192, 592, 18) + f'<g clip-path="url(#s)">{rays(600, 640, 1000, 40, .06)}</g>{body}{labels}', defs)


if __name__ == "__main__":
    assert stats([("", 1), ("", 2), ("", 0), ("", 5)]) == (8, 2, 5)
    calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    skyline([[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in calendar["weeks"]])
