#!/usr/bin/env python3
"""Blog-Lektorat: einen Journal-Post als sauberes Markdown fuers Word-Dokument exportieren.

Kein Teil des Hugo-Builds. Liest `src/growthtogether.at/content/journal/<slug>.md`, entfernt
Front-Matter, HTML-Kommentare und Bild-Zeilen, setzt Titel + Eckdaten oben und listet alle
Links des Posts auf. Das Ergebnis geht danach durch `prep.py` und `md2docx_konzept.js`
(strategie/tools/docx-layout), siehe Skill `blog-lektorat`.

Aufruf:
    python3 tools/blog-lektorat/export_post.py <slug> <ausgabe.md>
    python3 tools/blog-lektorat/export_post.py <slug> <ausgabe.md> --check-links
    python3 tools/blog-lektorat/export_post.py --list
"""
import pathlib
import re
import sys
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
JOURNAL = ROOT / "src" / "growthtogether.at" / "content" / "journal"


def split_front_matter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, flags=re.S)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def clean_body(body: str) -> str:
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"^\s*!\[[^\]]*\]\([^)]*\)\s*$", "", body, flags=re.M)
    body = re.sub(r"</?(figure|figcaption|picture|img|source)\b[^>]*>", "", body, flags=re.I)
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def find_links(body: str):
    links = re.findall(r"\[[^\]]*\]\((https?://[^)\s]+)\)", body)
    links += re.findall(r"href=[\"'](https?://[^\"']+)[\"']", body)
    links += re.findall(r"(?<![\(\"'=])\bhttps?://[^\s)<>\"']+", body)
    links = [u.replace("&amp;", "&") for u in links]
    seen, out = set(), []
    for url in links:
        url = url.rstrip(".,;")
        if url not in seen:
            seen.add(url)
            out.append(url)
    return out


def check(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return f"OK ({r.status})"
    except Exception as e:  # Netz, 403 durch Bot-Schutz etc.: nur melden, nicht raten
        return f"nicht pruefbar ({type(e).__name__}: {e})"


def main(argv):
    if "--list" in argv:
        for p in sorted(JOURNAL.glob("*.md")):
            if p.name != "_index.md":
                print(p.stem)
        return 0
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 2
    slug, out_path = args
    src = JOURNAL / f"{slug}.md"
    if not src.exists():
        print(f"Post nicht gefunden: {src}. Mit --list die Slugs anzeigen.")
        return 1
    fm, body = split_front_matter(src.read_text(encoding="utf-8"))
    body = clean_body(body)
    status = "Entwurf (draft)" if fm.get("draft") else "live"
    lines = [
        f"# {fm.get('title', slug)}",
        "",
        f"*Kategorie: {fm.get('category', '–')} · Lesezeit: {fm.get('readingTime', '–')} min · "
        f"Stand: {fm.get('lastmod', fm.get('date', '–'))} · Status: {status}*",
        "",
        f"**Meta-Beschreibung:** {fm.get('description', '–')}",
        "",
        "---",
        "",
        body,
        "",
        "---",
        "",
        "## Links in diesem Post",
        "",
    ]
    links = find_links(body)
    if not links:
        lines.append("Keine externen Links.")
    for url in links:
        suffix = f" — {check(url)}" if "--check-links" in argv else ""
        lines.append(f"- {url}{suffix}")
    pathlib.Path(out_path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Geschrieben: {out_path} ({len(links)} Links)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
