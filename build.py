#!/usr/bin/env python3
"""Edit CONFIG, then run `python build.py` to rebuild README.md and the SVGs."""
from pathlib import Path
from html import escape


CONFIG = {
    "name": "DIP SAHA",

    "role": "Associate Specialist, Tech Support",
    "identity": "Problem Solver | Aspiring Software Engineer",

    "tagline": "Debugging problems. Building solutions. Always evolving.",

    "typing": [
        "Solving real-world technical problems",
        "Exploring full-stack development",
        "Learning C++ and problem solving",
        "Building meaningful software",
        "Exploring AI and emerging technologies"
    ],

    "intro": (
        "I'm a tech support professional at Themeum, working with "
        "WordPress products and solving real-world technical challenges. "
        "My experience in troubleshooting, debugging and understanding "
        "complex software issues has shaped my interest in software "
        "engineering. I'm currently expanding my programming skills and "
        "working towards becoming a well-rounded software developer. "
        "I believe in understanding problems deeply, writing clean code "
        "and continuously learning."
    ),

    "about": {
        "Current role": "Associate Specialist, Tech Support @ Themeum",
        "Background": "Technical Support, WordPress & Plugin Troubleshooting",
        "Experience": "Technical support and software problem solving",
        "Interests": (
            "Software Engineering, Backend Development, "
            "AI/ML, Cybersecurity, Automation & Robotics"
        ),
        "Learning now": "C++ Fundamentals, Web Development & Programming",
        "Goal": (
            "Become a strong software engineer and contribute "
            "to meaningful real-world technology"
        ),
        "Specialization": (
            "Technical Troubleshooting, Debugging & Problem Solving"
        )
    },

    # Keep these empty until you can confidently demonstrate
    # professional proficiency in the technologies.
    "proficient": [
    ],

    "learning": [
        "react",
        "nextjs",
        "python",
        "js"
    ],

    "learning_notes": {
        "Web Development": "REACT, NEXTJS, HTML, PHP, PYTHON, CSS, JavaScript",
        "Exploring": (
            "Backend Engineering, AI/ML, Cybersecurity, "
            "Automation & Robotics"
        )
    },

    # Add actual repository URLs when your projects are published.
    # Avoid presenting planned projects as completed projects.
    "projects": [
    (
        "RentMate — Rental Management Platform",
        """- Developed a full-stack rental management platform using Django, enabling landlords and tenants to manage properties, payments, and maintenance requests.
- Implemented property listing and search functionality with OpenStreetMap API integration for location-based discovery.
- Built tenant and landlord dashboards backed by MySQL for everyday property management workflows.
- Designed automated rent tracking, invoicing, and maintenance request workflows to streamline landlord-tenant operations.""",
        "Django · Tailwind CSS · MySQL · OpenStreetMap API",
        "",
        "",
        "Completed"
    ),
    (
        "TogglePilot — WordPress Plugin Manager",
        """- Built a custom WordPress admin-bar interface for instantly activating and deactivating extensions.
- Implemented real-time AJAX-based extension switching without requiring users to visit the Plugins page.
- Developed a Troubleshooting Mode that temporarily disables selected extensions and restores their exact previous state.
- Designed client-side search and grouping to quickly locate active and inactive extensions.""",
        "WordPress · PHP · JavaScript · AJAX · WordPress REST/Admin APIs · CSS",
        "",
        "",
        "Completed"
    ),
    (
        "WP Support Monitor — WordPress Support Forum Tracker",
        """- Built a Chrome Extension (Manifest V3) to monitor WordPress.org support forums in real time.
- Implemented smart detection of pending support requests and customer replies awaiting agent response.
- Designed a duplicate-free notification system using the Chrome Alarms and Notifications APIs.
- Maintained a live support queue with unread tracking using persistent local storage and badge counters.""",
        "JavaScript · Chrome Extensions · Manifest V3 · Chrome Alarms API · Chrome Notifications API",
        "",
        "",
        "Completed"
    ),
],

    "links": {
        "LinkedIn": "https://www.linkedin.com/in/dip-saha-5b87a9207/",
        "Email": "saha.dipofficial171@gmail.com",
        "Portfolio": "https://dipsaha.vercel.app/",
    }
}


TOOLBOX = [
    "cpp",
    "html",
    "css",
    "js",
    "ts",
    "py",
    "php",
    "react",
    "tailwind",
    "nextjs",
    "nodejs",
    "express",
    "postgres",
    "mysql",
    "mongodb",
    "prisma",
    "git",
    "github",
    "vscode",
    "postman",
    "linux",
    "docker"
]

NAMES = dict(zip(
    TOOLBOX,
    [
        "C++",
        "HTML5",
        "CSS3",
        "JavaScript",
        "TypeScript",
        "Python",
        "PHP",
        "React",
        "Tailwind CSS",
        "Next.js",
        "Node.js",
        "Express.js",
        "PostgreSQL",
        "MySQL",
        "MongoDB",
        "Prisma ORM",
        "Git",
        "GitHub",
        "VS Code",
        "Postman",
        "Linux",
        "Docker"
    ]
))

GROUPS = [
    ("Programming", "cpp js ts py php"),
    ("Frontend", "html css react tailwind nextjs"),
    ("Backend", "nodejs express php"),
    ("Database", "postgres mysql mongodb prisma"),
    ("Developer Tools", "git github vscode postman linux docker")
]

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
ASSETS = Path("assets"); GEN = ASSETS / "generated"

def svg(h, body, label, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {h}" role="img" aria-label="{escape(label)}">
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="720"><stop stop-color="#3B82F6"/><stop offset=".55" stop-color="#8B5CF6"/><stop offset="1" stop-color="#22D3EE"/></linearGradient></defs>
<style>text{{font-family:{SANS};fill:#E6EDF7}}.m{{font-family:{MONO};font-size:20px}}.d{{fill:#8B96AD}}.c{{fill:#22D3EE}}{css}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.alt{{display:none}}}}</style>
<rect width="720" height="{h}" rx="18" fill="#0B1020"/>{body}</svg>'''

def hero(c):
    size = min(60, int(1100 / max(len(c["name"]), 1)))
    # signature: a noisy signal (the problem) settles into a clean wave (the fix)
    trace = ("M0 340 L30 340 L42 305 L55 378 L68 318 L80 362 L96 292 L110 384 L126 322 L142 356 L158 316 L176 352 L194 330 L215 340"
             " C250 340 260 310 295 310 S340 370 380 370 S425 318 465 318 S510 356 550 356 S595 330 635 330 S690 340 720 340")
    n = len(c["typing"]); total = n * 4
    typed = "".join(f'<g class="t{" alt" if i else ""}" style="animation-delay:{i*4}s"><text class="m c" x="40" y="246">&gt; {escape(t)}<tspan class="k">_</tspan></text></g>' for i, t in enumerate(c["typing"]))
    on = 100 / n
    css = (f".t{{opacity:0;animation:t {total}s infinite}}@keyframes t{{0%{{opacity:1;clip-path:inset(0 100% 0 0)}}{on*.4:.1f}%{{clip-path:inset(0 0 0 0)}}{on-.1:.1f}%{{opacity:1}}{on:.1f}%,100%{{opacity:0}}}}"
           ".k{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
           ".w{stroke-dasharray:1;animation:w 6s ease-in-out infinite}@keyframes w{0%{stroke-dashoffset:1}55%,100%{stroke-dashoffset:0}}"
           "@media(prefers-reduced-motion:reduce){.t{opacity:1}}")
    body = (f'<text x="40" y="58" font-size="24" class="d">Hey there! I\'m</text>'
            f'<text x="38" y="120" font-size="{size}" font-weight="800">{escape(c["name"])}</text>'
            f'<text x="40" y="158" font-size="23">{escape(c["role"])}</text>'
            f'<text x="40" y="188" font-size="21" class="d">{escape(c["identity"])}</text>{typed}'
            f'<path d="{trace}" fill="none" stroke="#26304A" stroke-width="3"/>'
            f'<path class="w" pathLength="1" d="{trace}" fill="none" stroke="url(#g)" stroke-width="4" stroke-linejoin="round"/>'
            f'<text x="360" y="414" text-anchor="middle" font-size="24" font-weight="600">{escape(c["tagline"])}</text>')
    return svg(440, body, f'{c["name"]}, {c["role"]}, {c["identity"]}. {c["tagline"]}', css)

TERM = [("c","> initializing developer profile..."),("c","> loading skills..."),("c","> exploring new technologies..."),("c","> status: always learning"),
 ("","$ whoami"),("d","Developer & Problem Solver"),("","$ current_focus"),("d","Building projects and learning new technologies"),
 ("","$ interests"),("d","Web Development, Backend Engineering,"),("d","AI, Automation, and Open Source"),
 ("","$ mission"),("d","Build meaningful things through technology.")]

def terminal():
    body = '<circle cx="28" cy="26" r="7" fill="#3B82F6"/><circle cx="50" cy="26" r="7" fill="#8B5CF6"/><circle cx="72" cy="26" r="7" fill="#22D3EE"/><path d="M0 50H720" stroke="#26304A"/>'
    y = 88
    for i, (k, t) in enumerate(TERM):
        if i and t.startswith("$"): y += 10
        body += f'<text class="m l {k}" style="animation-delay:{i*.35:.2f}s" x="28" y="{y}">{escape(t)}</text>'
        y += 30
    body += f'<rect class="k" x="28" y="{y-14}" width="11" height="20" fill="#22D3EE"/>'
    css = ".l{animation:in .2s both}@keyframes in{from{opacity:0}}.k{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
    return svg(y + 28, body, "Terminal. " + " ".join(t for _, t in TERM), css)

def waiting(text):
    return svg(120, f'<text class="m d" x="360" y="66" text-anchor="middle">{text}</text>', text)

def icons(ids):
    return f'<img src="https://skillicons.dev/icons?i={",".join(ids)}&theme=dark&perline=8" alt="{", ".join(NAMES.get(i, i) for i in ids)}" />'

def stack(c):
    chosen = [("Proficient", c["proficient"]), ("Currently learning", c["learning"])]
    out = []
    if not (c["proficient"] or c["learning"]):
        out.append("<!-- Sort these into proficient / learning in build.py -->\n_Toolbox awaiting sorting into proficient and learning._\n")
        chosen = [(g, ids.split()) for g, ids in GROUPS]
        return "\n".join(out + [f"**{g}**<br>\n{icons(i)}<br>\n{' · '.join(NAMES[x] for x in i)}{' · REST APIs' if g=='Backend' else ''}\n" for g, i in chosen])
    for label, ids in chosen:
        if not ids: continue
        out.append(f"### {label}\n")
        for g, members in GROUPS:
            hit = [x for x in members.split() if x in ids]
            if hit: out.append(f"**{g}**<br>\n{icons(hit)}<br>\n{', '.join(NAMES[x] for x in hit)}\n")
    return "\n".join(out)

def project(p):
    import re, textwrap
    name, desc, tech, repo, demo, status = p
    title, _, sub = name.partition(" — ")
    first = next((l.strip().lstrip("-• ") for l in desc.splitlines() if l.strip()), "")
    def text(x, y, s, size, fill="#E6EDF7", extra=""):
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'
    body = text(30, 52, title, 30, extra='font-weight="800"') + text(30, 82, sub, 18, "#22D3EE")
    for i, line in enumerate(textwrap.wrap(first, 68, max_lines=4, placeholder=" ...")):
        body += text(30, 122 + i * 27, line, 19, "#A9B4C9")
    x, y = 30, 122 + len(textwrap.wrap(first, 68, max_lines=4, placeholder=" ...")) * 27
    for t in [t.strip() for t in tech.replace("·", ",").split(",") if t.strip()]:
        w = int(len(t) * 8.8) + 26
        if x + w > 690:
            x, y = 30, y + 38
        body += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="#1B2340"/>' + text(x + w / 2, y + 20, t, 15, extra='text-anchor="middle"')
        x += w + 10
    foot = y + 70
    body += f'<circle cx="35" cy="{foot - 6}" r="5" fill="#22D3EE"/>' + text(50, foot, status, 16, "#A9B4C9")
    if repo or demo:
        body += text(690, foot, "View project", 16, "#60A5FA", 'text-anchor="end" font-weight="700"')
    card = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {foot + 28}" font-family="{escape(SANS)}">'
            '<defs><linearGradient id="g"><stop stop-color="#3B82F6"/><stop offset=".5" stop-color="#8B5CF6"/><stop offset="1" stop-color="#22D3EE"/></linearGradient></defs>'
            f'<rect x="1.5" y="1.5" width="717" height="{foot + 25}" rx="18" fill="#0B1020" stroke="url(#g)" stroke-width="2"/>'
            f'{body}</svg>')
    path = ASSETS / ("card-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + ".svg")
    path.write_text(card, encoding="utf-8")
    img_tag = f'<img src="{path.as_posix()}" width="100%" alt="{escape(name)}: {escape(first)}" />'
    url = repo or demo
    return f'<a href="{escape(url)}">{img_tag}</a>' if url else img_tag

def site_icon(name):
    art = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">'
           '<rect width="256" height="256" rx="60" fill="#242938"/>'
           '<g fill="none" stroke="#22D3EE" stroke-width="14"><circle cx="128" cy="128" r="80"/>'
           '<ellipse cx="128" cy="128" rx="36" ry="80"/><path d="M48 128H208"/></g></svg>')
    path = ASSETS / f"icon-{name.lower()}.svg"
    path.write_text(art)
    return f'<img src="{path.as_posix()}" width="40" alt="{name}" />'

def connect(c):
    out = []
    for k, v in c["links"].items():
        if v:
            url = "mailto:" + v if k == "Email" and not v.startswith("mailto:") else v
            icon = {"LinkedIn": "linkedin", "Email": "gmail"}.get(k)
            out.append(f'<a href="{escape(url)}">' + (f'<img src="https://skillicons.dev/icons?i={icon}" width="40" alt="{k}" />' if icon else site_icon(k)) + "</a>")
        else:
            out.append(f"[{k}]")
    return '<p align="center">\n' + "\n&nbsp;&nbsp;\n".join(out) + "\n</p>"

def img(path, alt):
    return f'<img src="{path}" width="100%" alt="{escape(alt)}" />'

def readme(c):
    about = "\n".join(f"| **{k}** | {v} |" for k, v in c["about"].items())
    learn = "\n".join(f"- **{k}:** {v}" for k, v in c["learning_notes"].items())
    return f'''{img("assets/hero.svg", c["name"] + ", " + c["role"] + ". " + c["tagline"])}

{connect(c)}

<p align="center"><a href="#featured-projects">Projects</a> &nbsp;|&nbsp; <a href="#stack">Stack</a> &nbsp;|&nbsp; <a href="#activity">Activity</a> &nbsp;|&nbsp; <a href="#connect">Connect</a></p>

{img("assets/terminal.svg", "Terminal: developer and problem solver, building projects and learning. Interests: web, backend, AI, automation, open source.")}

## About me

{c["intro"]}

| | |
|---|---|
{about}

## Featured projects

{chr(10).join(project(p) for p in c["projects"])}


## Activity

{img("assets/generated/stats.svg", "GitHub statistics: commits, pull requests, issues, repositories, streaks and languages")}

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg" />
  {img("assets/generated/snake.svg", "Animated GitHub contribution graph")}
</picture>

### Recent public activity

<!--ACTIVITY:START-->
_Appears after the first workflow run._
<!--ACTIVITY:END-->

## Connect

Have a problem worth solving or a project to build together? Say hello.

{connect(c)}
'''

if __name__ == "__main__":
    GEN.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero.svg").write_text(hero(CONFIG))
    (ASSETS / "terminal.svg").write_text(terminal())
    for f in ("stats", "snake", "snake-dark"):
        p = GEN / f"{f}.svg"
        if not p.exists(): p.write_text(waiting("Run the Update profile workflow to fill this"))
    Path("README.md").write_text(readme(CONFIG))
