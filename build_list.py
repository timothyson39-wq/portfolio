"""Regenerate the projects-first layout after editing index.html."""
from pathlib import Path

root = Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
about = html.index('<section class="section" id="about"')
projects = html.index('<section class="section" id="projects"')
skills = html.index('<section class="section" id="skills"')
html = html[:about] + html[projects:skills] + html[about:projects] + html[skills:]
html = html.replace('<body>', '<body class="list">').replace(
    'href="list.html">List view →', 'href="index.html">Card view →'
).replace("Timothy Son | Portfolio", "Timothy Son | Portfolio list").replace(
    '<a href="#about">About</a><a href="#projects">Projects</a>',
    '<a href="#projects">Projects</a><a href="#about">About</a>'
)
(root / "list.html").write_text(html, encoding="utf-8")
