"""Regenerate the README's original SVG artwork: python3 scripts/generate_visuals.py.

Standard library only. Diagrams describe project scope, never financial results
or application interfaces. Actual application screenshots are stored separately.
"""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
PALETTES = {
    "light": {"bg": "#f4f7f8", "ink": "#142b33", "muted": "#526972", "line": "#cfdddf", "accent": "#087c68", "soft": "#e0eeea"},
    "dark": {"bg": "#101c22", "ink": "#edf5f5", "muted": "#a5bbc1", "line": "#2d444d", "accent": "#64d9b7", "soft": "#19382f"},
}


def text(x, y, value, size=20, color="ink", weight=400, extra=""):
    return f'<text x="{x}" y="{y}" fill="{{{color}}}" font-size="{size}" font-weight="{weight}" {extra}>{escape(value)}</text>'


def rect(x, y, w, h, fill="bg", stroke="line", radius=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{{{fill}}}" stroke="{{{stroke}}}"/>'


def line(x1, y1, x2, y2, color="line", width=2, extra=""):
    return f'<path d="M{x1} {y1}H{x2}" fill="none" stroke="{{{color}}}" stroke-width="{width}" {extra}/>' if y1 == y2 else f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{{{color}}}" stroke-width="{width}" {extra}/>'


def write(name, width, height, title, description, body):
    for theme, palette in PALETTES.items():
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(title)}</title>\n<desc id="desc">{escape(description)}</desc>\n'
            '<g font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">\n'
            + "\n".join(body) + "\n</g>\n</svg>\n"
        )
        for token, value in palette.items():
            svg = svg.replace("{" + token + "}", value)
        (ASSETS / f"{name}-{theme}.svg").write_text(svg, encoding="utf-8")


def identity(mobile=False):
    width, height = (640, 260) if mobile else (1200, 290)
    x = 34 if mobile else 48
    body = [
        rect(0.5, 0.5, width - 1, height - 1, radius=16),
        text(x, 47, "PERSONAL PORTFOLIO", 15, "muted", 500, 'letter-spacing="3"'),
        text(x, 126 if mobile else 144, "Maxime Farré", 59 if mobile else 76, weight=600, extra='letter-spacing="-3"'),
        text(x, 178 if mobile else 198, "Finance, data & systems.", 29 if mobile else 34, "muted"),
        line(x, height - 36, x + 72, height - 36, "accent", 3),
    ]
    if mobile:
        body.append(text(552, 47, "MF /", 18, "accent", 600))
    else:
        for index in range(3):
            body.append(rect(904 + index * 32, 66 + index * 28, 130, 130, "bg", "line", 18))
        body.extend([
            line(938, 104, 984, 104, "accent", 3),
            line(938, 104, 938, 150, "accent", 3),
            text(1004, 214, "MF", 29, "accent", 500),
        ])
    write("identity-mobile" if mobile else "identity", width, height,
          "Maxime Farré", "Finance, data & systems. Personal technology portfolio.", body)


def canvas(label, footer):
    return [
        rect(0.5, 0.5, 599, 415, radius=10),
        text(32, 42, label, 15, "muted", 500, 'letter-spacing="2"'),
        line(32, 66, 568, 66),
        line(32, 362, 568, 362),
        text(32, 390, footer, 16, "muted"),
    ]


def financial_data():
    body = canvas("DATA ARCHITECTURE", "LOCAL STORAGE / SHARED RESEARCH FOUNDATION")
    for y, label in [(135, "Macro"), (222, "Markets")]:
        body += [rect(32, y - 36, 136, 64), text(100, y + 3, label, 22, extra='text-anchor="middle"'), line(168, y - 4, 248, 178)]
    body += [
        rect(248, 138, 138, 80, "soft", "accent"),
        text(317, 185, "DuckDB", 25, "accent", 600, 'text-anchor="middle"'),
        line(386, 178, 432, 178, "accent"),
        rect(432, 138, 136, 80),
        text(500, 172, "Python", 23, weight=500, extra='text-anchor="middle"'),
        text(500, 198, "+ CLI", 18, "muted", extra='text-anchor="middle"'),
        text(32, 315, "Collect. Validate. Reuse.", 29, weight=500, extra='letter-spacing="-0.5"'),
    ]
    write("projects/financial-data", 600, 416, "Financial Data Engine — architecture",
          "Macro and market providers feed a local DuckDB store, exposed through Python and a CLI. Concept diagram, not an application screenshot.", body)


def patrimoine():
    body = canvas("PERSONAL FINANCE", "LOCAL-FIRST / NO PERSONAL DATA SHOWN")
    for x, label in [(32, "Accounts"), (217, "Investments"), (402, "Cash flows")]:
        body += [rect(x, 108, 166, 70), text(x + 83, 151, label, 21, weight=500, extra='text-anchor="middle"'),
                 line(x + 83, 178, 300, 252)]
    body += [rect(167, 252, 266, 66, "soft", "accent"),
             text(300, 293, "Wealth overview", 25, "accent", 500, 'text-anchor="middle"')]
    write("projects/patrimoine", 600, 416, "Patrimoine App — scope",
          "Accounts, investments and cash flows connect to a local wealth overview. Concept diagram only; no personal financial data or interface mockup.", body)


def numerus():
    body = canvas("BUSINESS WORKFLOWS", "OCCIFLOC / PRIVATE INTERNAL SOFTWARE")
    for index, (x, label) in enumerate([(32, "Quoting"), (217, "Orders"), (402, "Production")]):
        body += [text(x + 83, 143, f"0{index + 1}", 18, "muted", 500, 'text-anchor="middle"'),
                 rect(x, 168, 166, 84, "soft" if index == 2 else "bg", "accent" if index == 2 else "line"),
                 text(x + 83, 218, label, 23, "accent" if index == 2 else "ink", 500, 'text-anchor="middle"')]
        if index < 2:
            body.append(line(x + 166, 210, x + 185, 210, "accent", 2))
    body.append(text(32, 320, "From quote to production.", 29, weight=500, extra='letter-spacing="-0.5"'))
    write("projects/numerus", 600, 416, "Numerus — internal workflow",
          "Quoting, orders and production for Occifloc. Workflow diagram only, with no client information or application screenshot.", body)


if __name__ == "__main__":
    identity()
    identity(mobile=True)
    financial_data()
    patrimoine()
    numerus()
