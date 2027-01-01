"""Builds stats.svg and the recent-activity list from the GitHub API. Standard library only."""
import json, os, re, sys, urllib.request
from pathlib import Path
sys.path.insert(0, ".")
from build import svg, escape

def api(url, data=None):
    req = urllib.request.Request("https://api.github.com/" + url, data and json.dumps(data).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile"})
    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)

Q = """query($u:String!,$c:String){user(login:$u){
 contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions totalRepositoriesWithContributedCommits
  contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}
 repositories(first:100,after:$c,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount pageInfo{hasNextPage endCursor}
  nodes{stargazerCount languages(first:10){edges{size node{name}}}}}}}"""

def streaks(days):
    best = run = 0
    for n in days:
        run = run + 1 if n else 0
        best = max(best, run)
    tail = days if days[-1] else days[:-1]  # an empty today does not end a streak yet
    cur = 0
    for n in reversed(tail):
        if not n: break
        cur += 1
    return cur, best

def card(cc, repos, total):
    days = [d["contributionCount"] for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    cur, best = streaks(days)
    langs, stars = {}, 0
    for r in repos:
        stars += r["stargazerCount"]
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    items = [("Contributions", cc["contributionCalendar"]["totalContributions"]), ("Commits", cc["totalCommitContributions"]),
             ("Pull requests", cc["totalPullRequestContributions"]), ("Issues", cc["totalIssueContributions"]),
             ("Current streak (days)", cur), ("Longest streak (days)", best),
             ("Public repositories", total), ("Repos committed to", cc["totalRepositoriesWithContributedCommits"]), ("Stars earned", stars)]
    body = '<text x="32" y="46" font-size="24" font-weight="700">GitHub, past 12 months</text>'
    for i, (k, v) in enumerate(items):
        x, y = 32 + (i % 3) * 232, 104 + (i // 3) * 82
        body += f'<text x="{x}" y="{y}" font-size="34" font-weight="800" style="fill:url(#g)">{v:,}</text><text class="d" x="{x}" y="{y+26}" font-size="18">{k}</text>'
    top = sorted(langs.items(), key=lambda x: -x[1])[:5]
    size = sum(langs.values()) or 1
    body += '<text x="32" y="368" font-size="20" font-weight="700">Most-used languages (public repos)</text>'
    for i, (name, n) in enumerate(top):
        y, pct = 404 + i * 32, n / size * 100
        body += f'<text x="32" y="{y}" font-size="18">{escape(name)}</text><rect x="240" y="{y-13}" width="{max(pct*3.6,3):.0f}" height="12" rx="6" fill="url(#g)"/><text class="d" x="688" y="{y}" font-size="18" text-anchor="end">{pct:.1f}%</text>'
    return svg(570, body, "GitHub statistics. " + ", ".join(f"{k}: {v}" for k, v in items))

def activity(events):
    verbs = {"PushEvent": "Pushed to", "PullRequestEvent": "Pull request activity in", "IssuesEvent": "Issue activity in",
             "CreateEvent": "Created a branch, tag or repository in", "ReleaseEvent": "Published a release in"}
    lines = []
    for e in events:
        if e["type"] not in verbs: continue
        repo = e["repo"]["name"]
        line = f'- {verbs[e["type"]]} [{repo}](https://github.com/{repo}) on {e["created_at"][:10]}'
        if line not in lines: lines.append(line)
    return "\n".join(lines[:5]) or "_No recent public activity._"

if __name__ == "__main__":
    user = os.environ["GITHUB_REPOSITORY_OWNER"]
    repos, cursor = [], None
    while True:
        res = api("graphql", {"query": Q, "variables": {"u": user, "c": cursor}})
        if "errors" in res: sys.exit(str(res["errors"]))  # keep the last good card
        u = res["data"]["user"]; page = u["repositories"]
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]: break
        cursor = page["pageInfo"]["endCursor"]
    Path("assets/generated/stats.svg").write_text(card(u["contributionsCollection"], repos, page["totalCount"]))
    text = activity(api(f"users/{user}/events/public?per_page=50"))
    p = Path("README.md")
    p.write_text(re.sub(r"(<!--ACTIVITY:START-->\n).*?(\n<!--ACTIVITY:END-->)", lambda m: m[1] + text + m[2], p.read_text(), flags=re.S))
