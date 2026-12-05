#!/usr/bin/env python3
"""Content-Export fuer leoniekaiser.com — Website- und Blog-Texte als reiner Fliesstext.

Kein Teil des Hugo-Builds. Fuer SEO-/Redundanz-/KI-Detektor-Checks ausserhalb des Repos
gedacht. Extrahiert Text aus den Hugo-Templates (layouts/*/single.html,
layouts/_default/home.html), aus data/branchen.yaml und aus content/*.md Front-Matter
(fuer FAQ-Listen) bzw. Markdown-Koerper (fuer Blog-Posts).

Keine echte Hugo-Rendering-Engine: {{ ... }}-Template-Ausdruecke werden per Regex entfernt,
HTML-Tags gestrippt. Reicht fuer reinen Fliesstext, nicht fuer layoutgetreue Wiedergabe.
Die eine bekannte Ausnahme (Go-Template-Schleife statt Platzhalter) ist die FAQ-Range-
Schleife auf eu-ai-act/dsgvo, die stattdessen direkt aus dem Front-Matter gebaut wird, und
die branche-Unterseiten (Termine/Doku/Nachsorge/Sichtbarkeit), die aus data/branchen.yaml
zusammengesetzt werden statt aus der Template-Schleife.

Neu generieren: `python3 tools/content-export.py`
"""
import datetime
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "src" / "growthtogether.at"
OUT_DIR = ROOT / "content-export"
TODAY = datetime.date.today().isoformat()


def read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_go_template(html: str) -> str:
    return re.sub(r"\{\{-?.*?-?\}\}", "", html, flags=re.S)


def html_to_text(html: str) -> str:
    html = strip_go_template(html)
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S | re.I)
    html = re.sub(r"<(h1|h2|h3|h4|h5|p|li|div|section|aside|br|tr|dt|dd)\b[^>]*>", "\n", html, flags=re.I)
    html = re.sub(r"<[^>]+>", "", html)
    html = html.replace("&amp;", "&").replace("&nbsp;", " ").replace("&quot;", '"')
    html = re.sub(r"[ \t]+", " ", html)
    html = re.sub(r" *\n *", "\n", html)
    html = re.sub(r"\n{3,}", "\n\n", html)
    return "\n".join(line.strip() for line in html.split("\n")).strip()


def extract_main(html: str) -> str:
    m = re.search(r'\{\{\s*define\s+"main"\s*\}\}(.*)\{\{\s*end\s*\}\}\s*$', html, flags=re.S)
    return m.group(1) if m else html


def front_matter(md_text: str):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", md_text, flags=re.S)
    if not m:
        return {}, md_text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def page_text(layout_rel: str) -> str:
    html = read(SITE / "layouts" / layout_rel)
    return html_to_text(extract_main(html))


def faqs_from_content(content_rel: str) -> str:
    fm, _ = front_matter(read(SITE / "content" / content_rel))
    out = []
    for qa in fm.get("faqs", []) or []:
        out.append(f"{qa.get('q', '')}\n{qa.get('a', '')}")
    return "\n\n".join(out)


def build_branche_page(b: dict, static_aside: str, static_zusammenarbeit: str) -> str:
    parts = [f"## {b.get('branche', '')} ({b.get('url', '')})\n"]
    parts.append(f"{b.get('schmerz', '')} {b.get('intro', '')}\n")
    parts.append("### Was dabei möglich ist\n")
    for uc in b.get("usecases", []) or []:
        parts.append(f"**{uc.get('titel', '')}** — {uc.get('desc', '')}")
    beispiel = b.get("beispiel") or {}
    if beispiel:
        parts.append("\n### So könnte das in einer Praxis aussehen\n")
        parts.append(f"Vorher: {beispiel.get('ausgangssituation', '')}")
        parts.append(f"So setzen wir um: {beispiel.get('vorgehen', '')}")
        parts.append(f"Nachher: {beispiel.get('ergebnis', '')}")
    parts.append("\n" + static_aside)
    parts.append("\n" + static_zusammenarbeit)
    faq = b.get("faq") or []
    if faq:
        parts.append("\n### Häufige Fragen\n")
        for qa in faq:
            parts.append(f"{qa.get('q', '')}\n{qa.get('a', '')}")
    return "\n".join(p for p in parts if p.strip())


def extract_static_branche_blocks(branche_html: str):
    """Die zwei statischen Bloecke (Datenschutz-Aside, Zusammenarbeit-Schritte) aus
    branche/single.html, einmalig fuer alle vier Unterseiten gleich."""
    aside_m = re.search(
        r'<aside[^>]*>(.*?Speicherort und Schutzbedarf.*?)</aside>', branche_html, flags=re.S
    )
    aside = html_to_text(aside_m.group(1)) if aside_m else ""
    zus_m = re.search(
        r'(So sieht unsere Zusammenarbeit aus.*?)\{\{\s*with \$b\.faq', branche_html, flags=re.S
    )
    zus = html_to_text(zus_m.group(1)) if zus_m else ""
    return aside, zus


def build_website_texte() -> str:
    out = [
        "# Website-Texte — leoniekaiser.com (ohne Blog)",
        "",
        "Reiner Fließtext aller Nicht-Blog-Seiten, extrahiert aus den Hugo-Templates",
        '(`layouts/*/single.html`, `layouts/_default/home.html`) und `data/branchen.yaml`,',
        "per `tools/content-export.py`.",
        "",
        "**Kein Teil des Hugo-Builds.** Nur für Textanalyse/SEO-Tools gedacht (z. B.",
        "KI-Detektoren, Keyword-Checks, Redundanz-Checks). Der eigentliche Site-Text",
        "liegt weiterhin ausschließlich in den Templates/`branchen.yaml` — diese Datei",
        "ist eine Momentaufnahme und muss nach Textänderungen per Skript neu generiert werden.",
        "",
        f"**Stand: {TODAY}**",
        "",
        "---",
        "",
        "## Startseite (/)",
        "",
        page_text("_default/home.html"),
        "",
        "---",
        "",
        "## Über mich (/ueber-mich/)",
        "",
        page_text("ueber-mich/single.html"),
        "",
        "---",
        "",
        "## Leistungen – Übersicht (/leistungen/)",
        "",
        page_text("leistungen/single.html"),
        "",
        "---",
        "",
    ]

    branche_html = read(SITE / "layouts" / "branche" / "single.html")
    aside, zus = extract_static_branche_blocks(branche_html)
    branchen = yaml.safe_load(read(SITE / "data" / "branchen.yaml"))
    out.append("## Leistungs-Unterseiten (/leistungen/<bereich>/)\n")
    for b in branchen:
        out.append(build_branche_page(b, aside, zus))
        out.append("\n---\n")

    out += [
        "## EU AI Act für Praxen (/eu-ai-act/)",
        "",
        page_text("eu-ai-act/single.html"),
        "",
        faqs_from_content("eu-ai-act/_index.md"),
        "",
        "---",
        "",
        "## DSGVO in der Gesundheitspraxis (/dsgvo/)",
        "",
        page_text("dsgvo/single.html"),
        "",
        faqs_from_content("dsgvo/_index.md"),
        "",
        "---",
        "",
        "## FAQ (/faq/)",
        "",
        faqs_from_content("faq.md"),
        "",
        "---",
        "",
        "## Impressum (/impressum/)",
        "",
        page_text("impressum/single.html"),
        "",
        "---",
        "",
        "## Datenschutzerklärung (/datenschutz/)",
        "",
        page_text("datenschutz/single.html"),
        "",
    ]
    return "\n".join(out)


def build_blog_texte() -> str:
    posts = []
    for md_path in sorted((SITE / "content" / "journal").glob("*.md")):
        if md_path.stem == "_index":
            continue
        fm, body = front_matter(read(md_path))
        if fm.get("draft"):
            continue
        posts.append((fm, body, md_path.stem))
    posts.sort(key=lambda p: p[0].get("date", datetime.date.min))

    out = [
        "# Blog-Texte — leoniekaiser.com/blog",
        "",
        "Alle veröffentlichten Journal-Posts, chronologisch nach Erscheinungsdatum,",
        "aus `src/growthtogether.at/content/journal/*.md`, per `tools/content-export.py`.",
        "Bild-/HTML-Tags entfernt, Markdown-Fließtext unverändert übernommen.",
        "",
        "**Kein Teil des Hugo-Builds.** Momentaufnahme, nach neuen/geänderten Posts",
        "per Skript neu zu generieren.",
        "",
        f"**Stand: {TODAY}**",
        "",
        "---",
        "",
    ]
    for i, (fm, body, slug) in enumerate(posts, start=1):
        body_text = re.sub(r"<[^>]+>", "", body)
        body_text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body_text)
        body_text = re.sub(r"\n{3,}", "\n\n", body_text).strip()
        out.append(f"## Post {i}: {fm.get('title', slug)}")
        out.append("")
        out.append(f"**URL:** /blog/{fm.get('slug', slug)}/")
        out.append(
            f"**Veröffentlicht:** {fm.get('date', '')} · Kategorie: {fm.get('category', '')} "
            f"· Lesezeit: {fm.get('readingTime', '')} min"
        )
        out.append("")
        out.append(body_text)
        out.append("")
        out.append("---")
        out.append("")
    return "\n".join(out)


def main():
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "website-texte.md").write_text(build_website_texte(), encoding="utf-8")
    (OUT_DIR / "blog-texte.md").write_text(build_blog_texte(), encoding="utf-8")
    print(f"Geschrieben: {OUT_DIR / 'website-texte.md'}")
    print(f"Geschrieben: {OUT_DIR / 'blog-texte.md'}")


if __name__ == "__main__":
    main()
