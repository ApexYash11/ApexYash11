#!/usr/bin/env python3
"""Render assets/stats.svg (contributions, streak, heatmap) in the optic-blast theme.

CI mode (default when GITHUB_TOKEN is set): reads everything from the GitHub GraphQL API.
Offline mode: --html contributions.html plus the --commits/--prs/--reviews/--stars flags.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.request

USER = os.environ.get("GH_USER", "ApexYash11")
PAL = ["#231210", "#5a2a1a", "#b3241c", "#ff6a1a", "#fff3dc"]
LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

QUERY = """query($login:String!){user(login:$login){
 repositories(ownerAffiliations:OWNER,isFork:false,first:100){nodes{stargazerCount}}
 contributionsCollection{totalCommitContributions totalPullRequestContributions
  totalPullRequestReviewContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""


def from_api(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    u = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]
    c = u["contributionsCollection"]
    days = [(d["date"], d["contributionCount"], LEVEL[d["contributionLevel"]])
            for w in c["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return dict(days=days, total=c["contributionCalendar"]["totalContributions"],
                commits=c["totalCommitContributions"], prs=c["totalPullRequestContributions"],
                reviews=c["totalPullRequestReviewContributions"],
                stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]))


def from_html(path, a):
    t = open(path, encoding="utf-8").read()
    cells = {}
    for m in re.finditer(r"<td[^>]*>", t):
        s = m.group(0)
        d, l, i = (re.search(p, s) for p in (r'data-date="([\d-]+)"', r'data-level="(\d)"', r' id="([^"]+)"'))
        if d and l and i:
            cells[i.group(1)] = (d.group(1), int(l.group(1)))
    counts = {m.group(1): 0 if m.group(2) == "No" else int(m.group(2))
              for m in re.finditer(r'for="([^"]+)"[^>]*>\s*(No|\d+) contributions?', t)}
    days = sorted((d, counts.get(i, 0), l) for i, (d, l) in cells.items())
    return dict(days=days, total=a.total or sum(x[1] for x in days), commits=a.commits,
                prs=a.prs, reviews=a.reviews, stars=a.stars)


def streaks(days, today):
    active = [d for d in days if d[0] <= today]
    cur = 0
    for i, d in enumerate(reversed(active)):
        if d[1] > 0:
            cur += 1
        elif i == 0:      # today still open: don't break the streak yet
            continue
        else:
            break
    best = run = 0
    for d in active:
        run = run + 1 if d[1] > 0 else 0
        best = max(best, run)
    return cur, best


def render(s, today):
    cur, best = streaks(s["days"], today)
    best = s.get("best") or best
    cur = s.get("cur") or cur
    days = s["days"][-371:]
    first_dow = (dt.date.fromisoformat(days[0][0]).weekday() + 1) % 7  # Sunday=0
    cells, pitch, size, y0 = [], 21.5, 17, 298
    cols = (len(days) + first_dow + 6) // 7
    x0 = (1200 - ((cols - 1) * pitch + size)) / 2
    for n, (_, _, lvl) in enumerate(days):
        col, row = (n + first_dow) // 7, (n + first_dow) % 7
        delay = col * 0.025
        cells.append(
            f'<rect class="heat" x="{x0 + col * pitch:.1f}" y="{y0 + row * pitch:.1f}" width="{size}" height="{size}" rx="3" '
            f'fill="{PAL[lvl]}"><animate attributeName="opacity" from="0" to="1" dur="0.35s" '
            f'begin="{delay:.2f}s" fill="freeze"/></rect>')
    frac = min(1, cur / best) if best else 0
    bar_w = 480
    legend = "".join(f'<rect class="legend" x="{900 + i * 26}" y="468" width="17" height="17" rx="3" fill="{c}"/>' for i, c in enumerate(PAL))
    f = "Impact, 'Haettenschweiler', 'Anton', 'Arial Narrow', sans-serif"
    b = "'Helvetica Neue', Arial, sans-serif"
    css = f"""
.cap{{font-family:{b};font-size:25px;fill:#c9a98f}}
.meta{{font-family:{b};font-size:24px;fill:#b09380}}
.strong{{font-weight:700;fill:#fff3dc}}
.streak{{font-family:{f};font-size:104px;fill:#fff3dc}}
.streak-label{{font-family:{b};font-size:24px;fill:#c9a98f}}
.foot{{font-family:{b};font-size:17px;fill:#a98a75}}
.legend-label{{font-family:{b};font-size:17px;fill:#c9a98f}}
@media (max-width:640px){{
  .heat,.legend,.legend-label{{display:none}}
  .cap{{font-size:36px}}
  .meta{{font-size:26px}}
  .streak{{font-size:120px}}
  .streak-label{{font-size:32px}}
  .foot{{font-size:28px;y:320px}}
}}
@media (prefers-reduced-motion:reduce){{.pulse{{display:none}}}}
"""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 500" width="1200" height="500" role="img" aria-labelledby="t d">
<title id="t">{s["total"]:,} contributions, {cur}-day streak</title>
<desc id="d">Contribution heatmap for @{USER}: {s["total"]:,} contributions in the last year, current streak {cur} days, longest {best} days.</desc>
<style>{css}</style>
<defs>
<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="#b3241c"/><stop offset="0.7" stop-color="#ff6a1a"/><stop offset="1" stop-color="#fff3dc"/></linearGradient>
<filter id="g" x="-30%" y="-300%" width="160%" height="700%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="1200" height="500" rx="14" fill="#140909" stroke="#2a1210"/>
<text x="52" y="176" font-family="{f}" font-size="180" fill="#fff3dc" letter-spacing="2">{s["total"]:,}</text>
<text class="cap" x="56" y="228">contributions in the last year</text>
<text class="meta" x="56" y="266"><tspan class="strong">{s["commits"]}</tspan> commits  <tspan class="strong">{s["prs"]}</tspan> pull requests  <tspan class="strong">{s["reviews"]}</tspan> reviews  <tspan class="strong">{s["stars"]}</tspan> stars</text>
<text class="streak" x="700" y="128">{cur} day{"s" if cur != 1 else ""}</text>
<text class="streak-label" x="702" y="166">current streak, longest {best}</text>
<rect x="702" y="190" width="{bar_w}" height="12" rx="6" fill="#231210"/>
<rect x="702" y="190" width="{bar_w * frac:.0f}" height="12" rx="6" fill="url(#bar)"><animate attributeName="width" from="0" to="{bar_w * frac:.0f}" dur="1.2s" begin="0.3s" fill="freeze"/></rect>
<circle class="pulse" cx="{702 + bar_w * frac:.0f}" cy="196" r="9" fill="#ff6a1a" filter="url(#g)" opacity="0"><animate attributeName="opacity" values="0;0.9;0.5;0.9" dur="1.6s" begin="1.4s" repeatCount="indefinite"/></circle>
{chr(10).join(cells)}
<text class="foot" x="56" y="474">@{USER}, updated {today}</text>
<text class="legend-label" x="836" y="482" text-anchor="end">less</text>
{legend}
<text class="legend-label" x="1040" y="482">more</text>
</svg>'''


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--html"); p.add_argument("--out", default="assets/stats.svg")
    p.add_argument("--today", default=dt.date.today().isoformat())
    for k in ("total", "commits", "prs", "reviews", "stars"):
        p.add_argument(f"--{k}", type=int, default=0)
    p.add_argument("--cur", type=int, default=0); p.add_argument("--best", type=int, default=0)
    a = p.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    data = from_api(token) if token and not a.html else from_html(a.html, a) if a.html else sys.exit("need GITHUB_TOKEN or --html")
    data["cur"], data["best"] = a.cur, a.best
    open(a.out, "w", encoding="utf-8").write(render(data, a.today))
    print("wrote", a.out)
