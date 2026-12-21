"""Install the shared analytics loader in public HTML and its root mirrors."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "website"


def analytics_tag(depth):
    return f'<script async src="{"../" * depth}assets/analytics.js"></script>'


def main():
    changes = {}
    for page in SITE.rglob("*.html"):
        relative = page.relative_to(SITE)
        if relative == Path("projects.html"):  # Immediate redirect to research.html
            continue
        tag = analytics_tag(len(relative.parts) - 1)
        for path in (page, ROOT / relative):
            html = path.read_bytes().decode("utf-8")
            if re.search(r"googletagmanager\.com|google-analytics\.com|gtag\s*\(", html):
                raise ValueError(f"Check existing tracking on {path}")
            if "assets/analytics.js" in html:
                if html.count("assets/analytics.js") != 1 or tag not in html:
                    raise ValueError(f"Check analytics tag on {path}")
                continue
            head = re.search(r"(?im)^([ \t]*)<head>(\r?\n)", html)
            if not head:
                raise ValueError(f"Missing head on {path}")
            insertion = head[1] + "  " + tag + head[2]
            changes[path] = html[:head.end()] + insertion + html[head.end():]
    for path, html in changes.items():
        path.write_bytes(html.encode("utf-8"))
    print(f"Updated {len(changes)} HTML files")


if __name__ == "__main__":
    main()
