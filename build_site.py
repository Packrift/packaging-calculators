#!/usr/bin/env python3
"""Build the Packrift packaging calculators GitHub Pages site."""

from __future__ import annotations

from datetime import date
from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).parent
DOCS = ROOT / "docs"
TOOLS = DOCS / "tools"
BASE_URL = "https://packrift.github.io/packaging-calculators"
TODAY = date.today().isoformat()
INDEXNOW_KEY = "a2e3813b78b31c8e65db04dea2111803"


TOOLS_DATA = [
    {
        "slug": "carton-tape-yield-calculator",
        "title": "Carton Tape Yield Calculator",
        "description": "Estimate how many shipping cartons a tape roll can seal and the tape cost per carton.",
        "summary": "Plan tape rolls from carton count, seam length, strip count, overlap, and roll length.",
        "related": [
            ("Shop carton sealing tape", "https://packrift.com/collections/tape-strapping"),
            ("Packaging cost calculator", "https://packrift.com/pages/packaging-cost-calculator"),
        ],
        "html": """
          <label>Cartons to seal <input data-field="cartons" type="number" min="1" step="1" value="500"></label>
          <label>Average seam length (in) <input data-field="seam" type="number" min="1" step="0.1" value="18"></label>
          <label>Tape strips per carton <input data-field="strips" type="number" min="1" step="1" value="3"></label>
          <label>Overlap / waste per strip (in) <input data-field="overlap" type="number" min="0" step="0.1" value="2"></label>
          <label>Roll length (yards) <input data-field="rollYards" type="number" min="1" step="1" value="110"></label>
          <label>Cost per roll ($) <input data-field="rollCost" type="number" min="0" step="0.01" value="3.85"></label>
        """,
        "script": """
          const cartons = val("cartons");
          const inchesPerCarton = (val("seam") + val("overlap")) * val("strips");
          const totalYards = cartons * inchesPerCarton / 36;
          const rolls = Math.ceil(totalYards / val("rollYards"));
          const cartonsPerRoll = Math.floor((val("rollYards") * 36) / inchesPerCarton);
          const costPerCarton = rolls * val("rollCost") / cartons;
          show([
            ["Rolls needed", rolls.toLocaleString()],
            ["Cartons per roll", cartonsPerRoll.toLocaleString()],
            ["Total tape", totalYards.toFixed(1) + " yd"],
            ["Tape cost/carton", "$" + costPerCarton.toFixed(3)]
          ], costPerCarton > 0.03 ? "Tape is a meaningful per-order cost here. Check strip count, overlap, and carton size before buying." : "Tape cost is low per carton. Keep enough buffer rolls for rework and damaged cartons.");
        """,
    },
    {
        "slug": "stretch-film-roll-yield-calculator",
        "title": "Stretch Film Roll Yield Calculator",
        "description": "Estimate stretch-film feet, roll count, and cost per pallet for common warehouse wrap patterns.",
        "summary": "Model pallet wraps from pallet footprint, wrapped height, passes, overlap, film length, and film cost.",
        "related": [
            ("Shop stretch film", "https://packrift.com/collections/stretch-film"),
            ("Pallet covers and liners", "https://packrift.com/collections/pallet-covers-liners"),
        ],
        "html": """
          <label>Pallet length (in) <input data-field="length" type="number" min="1" step="0.1" value="48"></label>
          <label>Pallet width (in) <input data-field="width" type="number" min="1" step="0.1" value="40"></label>
          <label>Wrapped height (in) <input data-field="height" type="number" min="1" step="0.1" value="60"></label>
          <label>Film width (in) <input data-field="filmWidth" type="number" min="1" step="0.1" value="18"></label>
          <label>Overlap (%) <input data-field="overlap" type="number" min="0" max="90" step="1" value="50"></label>
          <label>Extra base/top wraps <input data-field="extra" type="number" min="0" step="1" value="4"></label>
          <label>Roll length (ft) <input data-field="rollFeet" type="number" min="1" step="1" value="1500"></label>
          <label>Cost per roll ($) <input data-field="rollCost" type="number" min="0" step="0.01" value="18.50"></label>
          <label>Pallets to wrap <input data-field="pallets" type="number" min="1" step="1" value="120"></label>
        """,
        "script": """
          const perimeter = 2 * (val("length") + val("width"));
          const effectiveWidth = val("filmWidth") * (1 - val("overlap") / 100);
          const passes = Math.ceil(val("height") / Math.max(effectiveWidth, 1)) + val("extra");
          const feetPerPallet = perimeter * passes / 12;
          const totalFeet = feetPerPallet * val("pallets");
          const rolls = Math.ceil(totalFeet / val("rollFeet"));
          const palletsPerRoll = Math.floor(val("rollFeet") / feetPerPallet);
          const costPerPallet = rolls * val("rollCost") / val("pallets");
          show([
            ["Rolls needed", rolls.toLocaleString()],
            ["Feet per pallet", feetPerPallet.toFixed(0) + " ft"],
            ["Pallets per roll", palletsPerRoll.toLocaleString()],
            ["Film cost/pallet", "$" + costPerPallet.toFixed(2)]
          ], val("overlap") >= 60 ? "High overlap improves containment but cuts roll yield quickly. Verify load stability before reducing it." : "This is a first-pass usage estimate. Load shape, pre-stretch, and operator technique can change real film usage.");
        """,
    },
    {
        "slug": "pallet-cover-size-calculator",
        "title": "Pallet Cover Size Calculator",
        "description": "Choose a practical pallet cover size from pallet footprint, load height, and overhang allowance.",
        "summary": "Calculate flat cover width, length, and minimum height for pallet covers and pallet top sheets.",
        "related": [
            ("Shop pallet covers", "https://packrift.com/collections/pallet-covers-liners"),
            ("Pallet cover sizing reference", "https://packrift.com/pages/pallet-cover-sizing-reference"),
        ],
        "html": """
          <label>Pallet length (in) <input data-field="length" type="number" min="1" step="0.1" value="48"></label>
          <label>Pallet width (in) <input data-field="width" type="number" min="1" step="0.1" value="40"></label>
          <label>Load height (in) <input data-field="height" type="number" min="1" step="0.1" value="54"></label>
          <label>Side overhang (in) <input data-field="side" type="number" min="0" step="0.1" value="2"></label>
          <label>Bottom drape (in) <input data-field="drape" type="number" min="0" step="0.1" value="4"></label>
          <label>Exposure level <select data-field="exposure"><option value="indoor">Indoor dust cover</option><option value="transit">Transit handling</option><option value="outdoor">Outdoor / weather risk</option></select></label>
        """,
        "script": """
          const coverWidth = val("width") + 2 * val("side");
          const coverLength = val("length") + 2 * val("side");
          const coverHeight = val("height") + val("drape");
          const exp = field("exposure").value;
          const gauge = exp === "outdoor" ? "3 mil or heavier" : exp === "transit" ? "2 to 3 mil" : "1.5 to 2 mil";
          const note = exp === "outdoor" ? "Outdoor storage needs stronger material and usually UV/weather review." : exp === "transit" ? "Transit covers should account for corners, fork handling, and load movement." : "Indoor dust covers can often use lighter material if the load is stable.";
          show([
            ["Minimum cover width", coverWidth.toFixed(1) + " in"],
            ["Minimum cover length", coverLength.toFixed(1) + " in"],
            ["Minimum cover height", coverHeight.toFixed(1) + " in"],
            ["Starting gauge", gauge]
          ], note);
        """,
    },
    {
        "slug": "label-roll-estimator",
        "title": "Label Roll Estimator",
        "description": "Estimate label rolls needed from order volume, labels per order, reprint rate, and labels per roll.",
        "summary": "Plan shipping label or product label roll quantities for fulfillment teams.",
        "related": [
            ("Label and tag index", "https://packrift.com/pages/best-value-label-tag-index"),
            ("Shop labels", "https://packrift.com/collections/labels-tags"),
        ],
        "html": """
          <label>Orders / units <input data-field="orders" type="number" min="1" step="1" value="2500"></label>
          <label>Labels per order <input data-field="labels" type="number" min="1" step="1" value="1"></label>
          <label>Reprint / spoilage (%) <input data-field="spoilage" type="number" min="0" max="50" step="0.5" value="3"></label>
          <label>Labels per roll <input data-field="perRoll" type="number" min="1" step="1" value="500"></label>
          <label>Cost per roll ($) <input data-field="rollCost" type="number" min="0" step="0.01" value="8.25"></label>
        """,
        "script": """
          const baseLabels = val("orders") * val("labels");
          const totalLabels = Math.ceil(baseLabels * (1 + val("spoilage") / 100));
          const rolls = Math.ceil(totalLabels / val("perRoll"));
          const extraLabels = rolls * val("perRoll") - totalLabels;
          const costPerOrder = rolls * val("rollCost") / val("orders");
          show([
            ["Rolls needed", rolls.toLocaleString()],
            ["Labels required", totalLabels.toLocaleString()],
            ["Buffer labels", extraLabels.toLocaleString()],
            ["Label cost/order", "$" + costPerOrder.toFixed(3)]
          ], val("spoilage") > 8 ? "Spoilage is high. Check printer alignment, label adhesive, and operator reprint workflow." : "Keep a buffer roll on hand if labels are mission-critical for outbound shipping.");
        """,
    },
    {
        "slug": "mailer-vs-box-decision-tool",
        "title": "Mailer vs Box Decision Tool",
        "description": "Compare whether a product is more likely to fit a mailer, padded mailer, rigid mailer, or corrugated box.",
        "summary": "Use product thickness, flexibility, fragility, weight, and edge profile to choose a first packaging format.",
        "related": [
            ("Shop mailers and boxes", "https://packrift.com/collections/boxes-mailers"),
            ("Box size calculator", "https://packrift.com/pages/box-size-calculator"),
            ("DIM weight calculator", "https://packrift.com/pages/dimensional-weight-calculator"),
        ],
        "html": """
          <label>Item thickness (in) <input data-field="thickness" type="number" min="0" step="0.1" value="0.75"></label>
          <label>Item weight (lb) <input data-field="weight" type="number" min="0" step="0.1" value="1.2"></label>
          <label>Flexibility <select data-field="flex"><option value="flexible">Flexible</option><option value="semi">Semi-rigid</option><option value="rigid">Rigid</option></select></label>
          <label>Fragility <select data-field="fragile"><option value="low">Low</option><option value="medium">Medium</option><option value="high">High</option></select></label>
          <label>Edges <select data-field="edges"><option value="soft">Soft / rounded</option><option value="some">Some corners</option><option value="sharp">Sharp / abrasive</option></select></label>
        """,
        "script": """
          let score = 0;
          score += val("thickness") > 1.25 ? 2 : val("thickness") > 0.75 ? 1 : 0;
          score += val("weight") > 3 ? 2 : val("weight") > 1 ? 1 : 0;
          score += field("flex").value === "rigid" ? 2 : field("flex").value === "semi" ? 1 : 0;
          score += field("fragile").value === "high" ? 3 : field("fragile").value === "medium" ? 1 : 0;
          score += field("edges").value === "sharp" ? 2 : field("edges").value === "some" ? 1 : 0;
          const path = score >= 6 ? "Corrugated box" : score >= 4 ? "Rigid or padded mailer" : score >= 2 ? "Padded mailer" : "Poly or paper mailer";
          const test = score >= 6 ? "Run a box-size and DIM-weight check before ordering cartons." : "Confirm closure strength and product bend/damage tolerance before switching formats.";
          show([
            ["Recommended first path", path],
            ["Risk score", score + " / 11"],
            ["Damage protection", score >= 6 ? "Higher" : score >= 3 ? "Moderate" : "Low"],
            ["Next check", score >= 6 ? "Box fit + DIM weight" : "Mailer size + seal"]
          ], test);
        """,
    },
]


STYLE = """
:root {
  --ink: #1f2933;
  --muted: #667085;
  --line: #e3e0da;
  --paper: #fff;
  --soft: #f6f5f2;
  --brand: #e86100;
  --brand-dark: #1a2640;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  color: var(--ink);
  background: #fbfaf7;
  line-height: 1.55;
}
a { color: #c4510c; text-decoration: none; font-weight: 700; }
a:hover { text-decoration: underline; }
.wrap { width: min(1120px, calc(100% - 32px)); margin: 0 auto; }
header {
  border-bottom: 1px solid var(--line);
  background: var(--paper);
}
.topbar {
  min-height: 72px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 14px;
  color: var(--brand-dark);
  font-weight: 900;
  letter-spacing: 0;
}
.brand img { width: 146px; height: auto; display: block; }
.nav { display: flex; flex-wrap: wrap; gap: 14px; font-size: 14px; }
main { padding: 32px 0 48px; }
.intro {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(280px, .75fr);
  gap: 28px;
  align-items: start;
  padding: 10px 0 28px;
}
h1 { margin: 0 0 10px; font-size: clamp(30px, 5vw, 52px); line-height: 1.06; color: var(--brand-dark); letter-spacing: 0; }
h2 { margin: 0 0 14px; font-size: 24px; line-height: 1.22; color: var(--brand-dark); letter-spacing: 0; }
p { margin: 0 0 14px; color: var(--muted); }
.note {
  border-left: 4px solid var(--brand);
  padding: 14px 16px;
  background: var(--soft);
  border-radius: 0 8px 8px 0;
}
.tool-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.tool-card,
.panel {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 20px;
}
.tool-card h2 { font-size: 19px; margin-bottom: 8px; }
.tool-card p { min-height: 50px; }
.tool-card .meta { color: var(--muted); font-size: 13px; margin-bottom: 10px; }
.tool-layout {
  display: grid;
  grid-template-columns: minmax(0, .95fr) minmax(320px, .75fr);
  gap: 20px;
  align-items: start;
}
.fields {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
label { display: grid; gap: 6px; font-size: 13px; color: #344054; font-weight: 800; }
input,
select {
  width: 100%;
  border: 1px solid #cfd4dc;
  border-radius: 6px;
  min-height: 42px;
  padding: 9px 10px;
  font: inherit;
  color: var(--ink);
  background: #fff;
}
input:focus,
select:focus {
  outline: 2px solid rgba(232, 97, 0, .22);
  border-color: var(--brand);
}
button {
  min-height: 44px;
  margin-top: 16px;
  padding: 10px 16px;
  border: 1px solid var(--brand);
  border-radius: 6px;
  background: var(--brand);
  color: #fff;
  font-weight: 900;
  cursor: pointer;
}
.result-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin-bottom: 14px; }
.metric { border: 1px solid var(--line); border-radius: 8px; padding: 12px; background: var(--soft); min-height: 82px; }
.metric strong { display: block; color: var(--brand-dark); font-size: 21px; line-height: 1.15; margin-top: 5px; overflow-wrap: anywhere; }
.metric span { display: block; color: var(--muted); font-size: 12px; font-weight: 800; text-transform: uppercase; }
.advice { border-top: 1px solid var(--line); padding-top: 14px; }
.links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.links a { border: 1px solid var(--line); border-radius: 999px; padding: 7px 10px; color: #344054; font-size: 13px; background: #fff; }
footer { border-top: 1px solid var(--line); padding: 24px 0 34px; color: var(--muted); background: var(--paper); font-size: 14px; }
code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
@media (max-width: 820px) {
  .intro,
  .tool-layout,
  .tool-grid { grid-template-columns: 1fr; }
  .topbar { align-items: flex-start; flex-direction: column; padding: 18px 0; }
}
@media (max-width: 560px) {
  .fields,
  .result-grid { grid-template-columns: 1fr; }
  main { padding-top: 20px; }
}
"""


def page_shell(title: str, description: str, body: str, canonical: str) -> str:
    return dedent(
        f"""\
        <!doctype html>
        <html lang="en">
        <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <title>{title} | Packrift Packaging Calculators</title>
        <meta name="description" content="{description}">
        <link rel="canonical" href="{canonical}">
        <link rel="icon" href="data:,">
        <link rel="stylesheet" href="{('../' if '/tools/' in canonical else '')}styles.css">
        </head>
        <body>
        <header>
          <div class="wrap topbar">
            <a class="brand" href="{BASE_URL}/">
              <img src="https://packrift.com/cdn/shop/files/Packrift_Distribution_Logo.png?v=1773934899" alt="Packrift">
              <span>Packaging calculators</span>
            </a>
            <nav class="nav" aria-label="Primary">
              <a href="{BASE_URL}/">Tools</a>
              <a href="https://packrift.com/pages/free-dimensional-weight-calculator-widget">Embed tools</a>
              <a href="https://packrift.com/collections/all">Shop supplies</a>
            </nav>
          </div>
        </header>
        <main>
          <div class="wrap">
        {body}
          </div>
        </main>
        <footer>
          <div class="wrap">
            <p>Built by <a href="https://packrift.com">Packrift</a>. These calculators are planning aids, not carrier, compliance, or safety guarantees. Verify final packaging specs before production ordering.</p>
          </div>
        </footer>
        </body>
        </html>
        """
    )


def render_index() -> str:
    cards = "\n".join(
        f"""
        <article class="tool-card">
          <div class="meta">Free packaging calculator</div>
          <h2>{tool["title"]}</h2>
          <p>{tool["summary"]}</p>
          <a href="tools/{tool["slug"]}.html">Open calculator</a>
        </article>
        """
        for tool in TOOLS_DATA
    )
    body = f"""
      <section class="intro">
        <div>
          <h1>Practical packaging calculators for ecommerce and warehouse teams</h1>
          <p>Use these lightweight tools to estimate tape usage, stretch-film yield, pallet-cover sizing, label-roll needs, and whether a product belongs in a mailer or a box.</p>
          <div class="links">
            <a href="https://packrift.com/pages/box-size-calculator">Packrift box size calculator</a>
            <a href="https://packrift.com/pages/dimensional-weight-calculator">DIM weight calculator</a>
            <a href="https://packrift.com/pages/poly-bag-thickness-selector">Poly bag selector</a>
          </div>
        </div>
        <aside class="note">
          <strong>Why this exists</strong>
          <p>Packaging teams often make these calculations in spreadsheets or rough head math. This public toolkit gives operators and developers a simple reference they can link to, audit, and adapt.</p>
        </aside>
      </section>
      <section class="tool-grid" aria-label="Packaging calculators">
        {cards}
      </section>
    """
    return page_shell(
        "Free Packaging Calculators",
        "Free packaging calculators from Packrift for tape yield, stretch film, pallet covers, labels, and mailer-vs-box decisions.",
        body,
        f"{BASE_URL}/",
    )


def render_tool(tool: dict) -> str:
    links = "\n".join(f'<a href="{href}">{label}</a>' for label, href in tool["related"])
    body = f"""
      <section class="intro">
        <div>
          <h1>{tool["title"]}</h1>
          <p>{tool["description"]}</p>
        </div>
        <aside class="note">
          <strong>Useful for</strong>
          <p>{tool["summary"]}</p>
        </aside>
      </section>
      <section class="tool-layout" data-tool>
        <div class="panel">
          <h2>Inputs</h2>
          <div class="fields">
            {dedent(tool["html"]).strip()}
          </div>
          <button type="button" data-calc>Calculate</button>
        </div>
        <div class="panel" aria-live="polite">
          <h2>Result</h2>
          <div class="result-grid" data-results></div>
          <p class="advice" data-advice></p>
          <div class="links">{links}</div>
        </div>
      </section>
      <script>
      (function () {{
        const root = document.querySelector("[data-tool]");
        const results = root.querySelector("[data-results]");
        const advice = root.querySelector("[data-advice]");
        function field(name) {{ return root.querySelector('[data-field="' + name + '"]'); }}
        function val(name) {{
          const node = field(name);
          const parsed = parseFloat(node ? node.value : 0);
          return Number.isFinite(parsed) ? parsed : 0;
        }}
        function show(items, note) {{
          results.innerHTML = items.map(([label, value]) => '<div class="metric"><span>' + label + '</span><strong>' + value + '</strong></div>').join("");
          advice.textContent = note;
        }}
        function calc() {{
          {dedent(tool["script"]).strip()}
        }}
        root.querySelector("[data-calc]").addEventListener("click", calc);
        root.querySelectorAll("[data-field]").forEach((node) => node.addEventListener("change", calc));
        calc();
      }})();
      </script>
    """
    return page_shell(
        tool["title"],
        tool["description"],
        body,
        f"{BASE_URL}/tools/{tool['slug']}.html",
    )


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main() -> None:
    TOOLS.mkdir(parents=True, exist_ok=True)
    write(DOCS / "styles.css", STYLE)
    write(DOCS / "index.html", render_index())
    for tool in TOOLS_DATA:
        write(TOOLS / f"{tool['slug']}.html", render_tool(tool))
    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/tools/{tool['slug']}.html" for tool in TOOLS_DATA]
    sitemap_urls = "\n".join(
        f"  <url><loc>{url}</loc><lastmod>{TODAY}</lastmod></url>" for url in urls
    )
    write(
        DOCS / "sitemap.xml",
        f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_urls}
</urlset>""",
    )
    write(DOCS / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml")
    write(DOCS / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write(
        ROOT / "README.md",
        f"""# Packrift Packaging Calculators

Public packaging calculators from Packrift.

Live site: {BASE_URL}/

## Tools

"""
        + "\n".join(f"- [{tool['title']}]({BASE_URL}/tools/{tool['slug']}.html)" for tool in TOOLS_DATA)
        + """

## Count Treatment

This is an owned Packrift GitHub Pages resource site. Count it as owned public URL-scale mentions and useful linkable assets, not as third-party editorial endorsements or independent referring domains.
""",
    )
    write(
        ROOT / "LICENSE",
        f"""MIT License

Copyright (c) {TODAY[:4]} Packrift

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""",
    )


if __name__ == "__main__":
    main()
