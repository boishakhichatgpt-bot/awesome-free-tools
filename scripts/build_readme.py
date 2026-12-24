#!/usr/bin/env python3
"""Build README.md from KitMint's tools.json.

Usage: python3 scripts/build_readme.py path/to/tools.json
Only pass the tools.json of the live site, so every link in the list works.
"""
import json, re, sys
from pathlib import Path

SITE = "https://kitmint.app"
SKIP = {"bangla-tools"}          # region-specific tools are kept out of this international list
ORDER = ["pdf-tools", "image-tools", "ai-tools", "video-tools", "text-tools", "developer-tools",
         "calculators", "business-tools", "utilities", "qr-barcode", "seo-tools",
         "subtitle-converters", "subtitle-editing", "video-calculators", "islamic-tools"]

def anchor(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")

def main(src):
    data = json.loads(Path(src).read_text(encoding="utf-8"))
    cats = {c["slug"]: c for c in data["categories"]}
    tools = [t for t in data["tools"] if t["category"] not in SKIP
             and "bangla" not in (t["name"] + " " + t.get("short", "")).lower()]
    by = {}
    for t in tools:
        by.setdefault(t["category"], []).append(t)
    order = [c for c in ORDER if c in by] + sorted(c for c in by if c not in ORDER)
    n = len(tools)
    out = [
        "# Awesome Free Tools",
        "",
        f"> A hand-organised list of **{n} free online tools** for PDFs, images, video, text, code, money and everyday tasks. "
        "Every tool works in the browser on phone and desktop, with no sign-up and no watermark.",
        "",
        f"![Tools](https://img.shields.io/badge/tools-{n}-0f766e) ![Price](https://img.shields.io/badge/price-free-16a34a) "
        "![Languages](https://img.shields.io/badge/languages-EN%20%7C%20ES%20%7C%20PT%20%7C%20ID-1e3a8a) "
        "![License](https://img.shields.io/badge/license-CC0-6b7280)",
        "",
        f"All tools in this list are part of [KitMint]({SITE}/), a free tool site. Most of them run fully in your browser, "
        "so your files are never uploaded. The AI tools send your text over an encrypted connection to an AI provider "
        "only to create the result, and nothing is stored.",
        "",
        "## Contents",
        "",
    ]
    for c in order:
        name = cats.get(c, {}).get("name", c.replace("-", " ").title())
        out.append(f"- [{name}](#{anchor(name)}) ({len(by[c])})")
    out += ["- [Other languages](#other-languages)", "- [Suggest a tool](#suggest-a-tool)", ""]
    for c in order:
        cat = cats.get(c, {})
        name = cat.get("name", c.replace("-", " ").title())
        out += [f"## {name}", ""]
        if cat.get("desc"):
            out += [cat["desc"], ""]
        for t in sorted(by[c], key=lambda x: x["name"].lower()):
            short = t.get("short", "").strip().rstrip(".")
            out.append(f"- [{t['name']}]({SITE}/{t['slug']}/) - {short}.")
        out += ["", f"[All {name} on KitMint]({SITE}/{c}/)", "", "**[⬆ back to top](#contents)**", ""]
    out += [
        "## Other languages",
        "",
        f"Every tool is also available in Spanish, Portuguese and Indonesian:",
        "",
        f"- Español: [{SITE}/es/]({SITE}/es/)",
        f"- Português: [{SITE}/pt/]({SITE}/pt/)",
        f"- Bahasa Indonesia: [{SITE}/id/]({SITE}/id/)",
        "",
        "## Suggest a tool",
        "",
        "Missing a tool you need every day? [Open an issue](../../issues/new) with what it should do. "
        "Found a broken link or a mistake? Issues and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).",
        "",
        "## License",
        "",
        "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)",
        "",
        "This list is released into the public domain under CC0.",
        "",
    ]
    Path(__file__).resolve().parent.parent.joinpath("README.md").write_text("\n".join(out), encoding="utf-8")
    print("README.md written with", n, "tools in", len(order), "categories")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tools.json")
