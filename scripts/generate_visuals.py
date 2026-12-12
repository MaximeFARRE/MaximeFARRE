"""Regenerate the README's original SVG artwork: python3 scripts/generate_visuals.py.

Standard library only. Diagrams describe architecture and operational workflows;
actual application screenshots are stored separately as PNG files.
"""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"

PALETTES = {
    "light": {
        "bg": "#f7f8fa",
        "surface": "#ffffff",
        "surface2": "#f1f3f6",
        "ink": "#111827",
        "muted": "#525d6d",
        "subtle": "#6b7688",
        "line": "#dce1e8",
        "line_strong": "#c4ccd8",
        "accent": "#b4690e",
        "accent_soft": "#fdf3e3",
        "accent_line": "#dfb276",
        "grid": "#e8ecf2",
    },
    "dark": {
        "bg": "#0e1217",
        "surface": "#151b23",
        "surface2": "#1b222c",
        "ink": "#f0f3f7",
        "muted": "#9aa5b4",
        "subtle": "#778294",
        "line": "#26303d",
        "line_strong": "#354254",
        "accent": "#e59a38",
        "accent_soft": "#241d12",
        "accent_line": "#6b4a1e",
        "grid": "#18202a",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, monospace"


def text(x, y, value, size=20, color="ink", weight=400, mono=False, extra=""):
    family = f' font-family="{FONT_MONO}"' if mono else ""
    return (
        f'<text x="{x}" y="{y}" fill="{{{color}}}" font-size="{size}" '
        f'font-weight="{weight}"{family} {extra}>{escape(value)}</text>'
    )


def rect(x, y, w, h, fill="surface", stroke="line", radius=12, stroke_width=1):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
        f'fill="{{{fill}}}" stroke="{{{stroke}}}" stroke-width="{stroke_width}"/>'
    )


def path(d, stroke="line", width=1.5, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{{{stroke}}}" stroke-width="{width}" {extra}/>'


def circle(cx, cy, r, fill="accent", stroke=None):
    stroke_attr = f' stroke="{{{stroke}}}" stroke-width="1.5"' if stroke else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{{{fill}}}"{stroke_attr}/>'


def write(name, width, height, title, description, body):
    for theme, palette in PALETTES.items():
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(title)}</title>\n'
            f'<desc id="desc">{escape(description)}</desc>\n'
            f'<g font-family="{FONT_SANS}">\n'
            + "\n".join(body)
            + "\n</g>\n</svg>\n"
        )
        for token, value in palette.items():
            svg = svg.replace("{" + token + "}", value)
        (ASSETS / f"{name}-{theme}.svg").write_text(svg, encoding="utf-8")


def identity(mobile=False):
    width, height = (640, 264) if mobile else (1200, 272)
    x = 32 if mobile else 48
    body = [rect(0.5, 0.5, width - 1, height - 1, fill="bg", stroke="line", radius=14)]

    # Subtle architectural right-side grid & minimal yield/signal geometry (desktop)
    if not mobile:
        for gx in range(840, 1170, 44):
            body.append(path(f"M{gx} 26V246", stroke="grid", width=1))
        for gy in range(44, 240, 44):
            body.append(path(f"M820 {gy}H1164", stroke="grid", width=1))
        # Subtle institutional curve motif (stylized term-structure contour, decorative)
        body.append(
            path(
                "M840 198 C895 190, 930 156, 982 140 C1034 124, 1084 114, 1148 92",
                stroke="accent",
                width=2.5,
                extra='stroke-linecap="round"',
            )
        )
        body.append(
            path(
                "M840 218 C898 206, 945 186, 995 174 C1048 162, 1094 156, 1148 144",
                stroke="line_strong",
                width=1.75,
                extra='stroke-dasharray="5 5" stroke-linecap="round"',
            )
        )
        for cx, cy in [(840, 198), (982, 140), (1148, 92)]:
            body.append(circle(cx, cy, 4, fill="accent"))
        # Corner institutional monogram badge
        body.append(rect(1090, 28, 66, 30, fill="accent_soft", stroke="accent_line", radius=7))
        body.append(text(1123, 48, "MF", 14, "accent", 600, mono=True, extra='text-anchor="middle"'))
        # Minimal bottom-right coordinates
        body.append(text(1156, 238, "PARIS · ESILV · AMF", 12, "subtle", 500, mono=True, extra='text-anchor="end" letter-spacing="1.4"'))
    else:
        body.append(rect(544, 24, 64, 28, fill="accent_soft", stroke="accent_line", radius=7))
        body.append(text(576, 43, "MF", 13, "accent", 600, mono=True, extra='text-anchor="middle"'))

    eyebrow = "FINANCIAL ENGINEERING · QUANT SYSTEMS" if mobile else "FINANCIAL ENGINEERING  ·  ASSET MANAGEMENT  ·  QUANTITATIVE SYSTEMS"
    body.extend([
        text(x, 45, eyebrow, 12 if mobile else 13, "accent", 600, mono=True, extra='letter-spacing="1.6"'),
        text(x, 122 if mobile else 136, "Maxime Farré", 56 if mobile else 72, "ink", 600, extra='letter-spacing="-2.4"'),
        text(
            x,
            174 if mobile else 188,
            "Asset management, financial data & tooling." if mobile else "Asset management, financial data & quantitative tooling.",
            24 if mobile else 27,
            "muted",
            400,
        ),
        path(f"M{x} {height - 36}H{x + 76}", stroke="accent", width=3),
    ])

    write(
        "identity-mobile" if mobile else "identity",
        width,
        height,
        "Maxime Farré — Financial Engineering & Quantitative Systems",
        "Asset management, financial data & quantitative tooling. GitHub profile banner.",
        body,
    )


def diagram_frame(width, height, top_left, top_right, footer_left, footer_right):
    return [
        rect(0.5, 0.5, width - 1, height - 1, fill="bg", stroke="line", radius=14),
        text(36, 46, top_left, 14, "accent", 600, mono=True, extra='letter-spacing="1.6"'),
        text(width - 36, 46, top_right, 13, "muted", 500, mono=True, extra='text-anchor="end" letter-spacing="1"'),
        path(f"M36 68H{width - 36}", stroke="line", width=1),
        path(f"M36 {height - 62}H{width - 36}", stroke="line", width=1),
        text(36, height - 28, footer_left, 13, "subtle", 500, mono=True, extra='letter-spacing="0.8"'),
        text(width - 36, height - 28, footer_right, 13, "subtle", 500, mono=True, extra='text-anchor="end" letter-spacing="0.8"'),
    ]


def financial_data():
    w, h = 960, 600
    body = diagram_frame(
        w,
        h,
        "DATA INFRASTRUCTURE · LOCAL ENGINE",
        "44 CONNECTORS · 1,464 ACTIVE SERIES",
        "DECOUPLED LOCAL STORAGE · VERSIONED OBSERVATIONS",
        "ARCHITECTURE DIAGRAM",
    )

    # Left column: 4 provider groups
    sources = [
        ("Central Banks & Rates", "ECB · Fed · NY Fed · BoE · Bundesbank · BoJ · UST"),
        ("Macro & Liquidity", "FRED / ALFRED · BIS · Eurostat · World Bank · EIA"),
        ("Factors & Valuation", "Kenneth French · AQR · Shiller CAPE · Damodaran"),
        ("Markets & Volatility", "MSCI · Amundi · Cboe VIX / SKEW · VSTOXX · COT"),
    ]
    box_x, box_w, box_h = 36, 368, 86
    ys = [98, 202, 306, 410]
    hub_x, hub_y, hub_w, hub_h = 468, 198, 198, 200
    hub_mid_y = hub_y + hub_h / 2

    for y, (title, subtitle) in zip(ys, sources):
        mid_y = y + box_h / 2
        body.extend([
            rect(box_x, y, box_w, box_h, fill="surface", stroke="line", radius=10),
            text(box_x + 18, y + 34, title, 18, "ink", 600),
            text(box_x + 18, y + 61, subtitle, 13, "muted", 400),
            path(
                f"M{box_x + box_w} {mid_y:.0f} C{box_x + box_w + 32} {mid_y:.0f}, {hub_x - 32} {hub_mid_y:.0f}, {hub_x} {hub_mid_y:.0f}",
                stroke="line_strong",
                width=1.6,
            ),
            circle(box_x + box_w, mid_y, 3, fill="line_strong"),
        ])

    # Center hub: DuckDB store
    body.extend([
        rect(hub_x, hub_y, hub_w, hub_h, fill="accent_soft", stroke="accent_line", radius=14, stroke_width=1.5),
        text(hub_x + hub_w / 2, hub_y + 42, "LOCAL STORE", 12, "accent", 600, mono=True, extra='text-anchor="middle" letter-spacing="1.6"'),
        text(hub_x + hub_w / 2, hub_y + 92, "DuckDB", 32, "ink", 700, extra='text-anchor="middle"'),
        path(f"M{hub_x + 24} {hub_y + 114}H{hub_x + hub_w - 24}", stroke="accent_line", width=1),
        text(hub_x + hub_w / 2, hub_y + 144, "Point-in-time vintages", 14, "muted", 500, extra='text-anchor="middle"'),
        text(hub_x + hub_w / 2, hub_y + 168, "Health & QA checks", 14, "muted", 500, extra='text-anchor="middle"'),
        circle(hub_x, hub_mid_y, 4, fill="accent"),
        circle(hub_x + hub_w, hub_mid_y, 4, fill="accent"),
    ])

    # Right column: 2 downstream consumers
    out_x, out_w, out_h = 724, 200, 128
    consumers = [
        (146, "Python API & CLI", "pandas DataFrames", "Incremental sync & search"),
        (322, "Portfolio Engine", "Macro Terminal views", "Backtesting & optimizer"),
    ]
    for cy, title, l1, l2 in consumers:
        mid_y = cy + out_h / 2
        body.extend([
            path(
                f"M{hub_x + hub_w} {hub_mid_y:.0f} C{hub_x + hub_w + 28} {hub_mid_y:.0f}, {out_x - 28} {mid_y:.0f}, {out_x} {mid_y:.0f}",
                stroke="accent",
                width=2,
            ),
            rect(out_x, cy, out_w, out_h, fill="surface", stroke="line_strong", radius=12),
            text(out_x + 18, cy + 40, title, 18, "ink", 600),
            text(out_x + 18, cy + 72, l1, 14, "muted", 400),
            text(out_x + 18, cy + 96, l2, 14, "muted", 400),
            circle(out_x, mid_y, 3.5, fill="accent"),
        ])

    write(
        "projects/financial-data",
        w,
        h,
        "Financial Data Engine — Architecture",
        "44 macro and market data connectors feed a local versioned DuckDB store, serving Python, CLI, and Portfolio Engine.",
        body,
    )


def numerus():
    w, h = 960, 600
    body = diagram_frame(
        w,
        h,
        "INTERNAL ERP & CRM · OCCIFLOC",
        "PRIVATE PRODUCTION SOFTWARE",
        "CONFIDENTIAL B2B OPERATIONS · NO CLIENT DATA SHOWN",
        "WORKFLOW DIAGRAM",
    )

    stages = [
        ("01", "CRM & Leads", "Client accounts,", "commercial pipeline"),
        ("02", "Quoting", "Pricing engine,", "margin controls"),
        ("03", "Orders", "Validation, proofs,", "payment tracking"),
        ("04", "Production", "Workshop scheduling,", "fulfillment & delivery"),
    ]
    card_w, card_h = 198, 210
    gap = 32
    start_x = 36
    top_y = 114

    for idx, (num, title, l1, l2) in enumerate(stages):
        x = start_x + idx * (card_w + gap)
        is_last = idx == len(stages) - 1
        fill = "accent_soft" if is_last else "surface"
        stroke = "accent_line" if is_last else "line"
        body.extend([
            rect(x, top_y, card_w, card_h, fill=fill, stroke=stroke, radius=12, stroke_width=1.5 if is_last else 1),
            text(x + 20, top_y + 38, num, 14, "accent" if is_last else "subtle", 600, mono=True),
            text(x + 20, top_y + 84, title, 21, "ink", 600),
            path(f"M{x + 20} {top_y + 106}H{x + card_w - 20}", stroke="accent_line" if is_last else "line", width=1),
            text(x + 20, top_y + 138, l1, 14, "muted", 400),
            text(x + 20, top_y + 162, l2, 14, "muted", 400),
        ])
        if idx < len(stages) - 1:
            ax1 = x + card_w + 4
            ax2 = x + card_w + gap - 4
            ay = top_y + card_h / 2
            body.append(path(f"M{ax1} {ay:.0f}H{ax2}", stroke="accent", width=2))
            body.append(path(f"M{ax2 - 6} {ay - 5:.0f}L{ax2} {ay:.0f}L{ax2 - 6} {ay + 5:.0f}", stroke="accent", width=2))

    # Bottom shared operational layer
    bar_y = 376
    body.extend([
        rect(36, bar_y, w - 72, 114, fill="surface2", stroke="line", radius=12),
        text(60, bar_y + 36, "SHARED OPERATIONAL LAYER", 12, "accent", 600, mono=True, extra='letter-spacing="1.6"'),
        text(60, bar_y + 68, "End-to-end B2B execution from quote to workshop delivery.", 21, "ink", 600),
        text(60, bar_y + 94, "Automated follow-ups  ·  Margin & cash-flow visibility  ·  Production status sync", 14, "muted", 400),
    ])

    # Subtle vertical links from each stage down to operational layer
    for idx in range(len(stages)):
        cx = start_x + idx * (card_w + gap) + card_w / 2
        body.append(path(f"M{cx:.0f} {top_y + card_h}V{bar_y}", stroke="line_strong", width=1.4, extra='stroke-dasharray="4 4"'))

    write(
        "projects/numerus",
        w,
        h,
        "Numerus — Internal ERP & CRM Workflow",
        "Quoting, orders, production tracking and operational automation for Occifloc. Workflow diagram only; no client data.",
        body,
    )


if __name__ == "__main__":
    identity(mobile=False)
    identity(mobile=True)
    financial_data()
    numerus()
