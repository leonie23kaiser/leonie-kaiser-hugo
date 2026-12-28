---
name: blog-lektorat
description: >-
  Lektorat-Schleife für Journal-Posts auf leoniekaiser.com. Exportiert einen
  Post als Word-Dokument im Marken-Layout (inkl. Linkliste) zum Prüfen und
  liest Leonies Änderungsliste wieder ein: Treffer prüfen, als Alt/Neu-Tabelle
  zeigen, nach ihrem Ja einarbeiten. Use when: "gib mir den aktuellen Text von
  Post …", "Post als Word", "Lektorat", "Änderungen einarbeiten", "diese
  Änderungen noch machen", "Feinschliff Post #N".
---

# blog-lektorat — Export und Re-Import für Journal-Posts

Fachliche Texte laufen über mehrere Prüfrunden (Lektorat, Feinschliff). Dieser
Skill ersetzt das Hin- und Herkopieren. Posts liegen in
`src/growthtogether.at/content/journal/<slug>.md`. Texte in Sie-Form,
`AGENTS.md` ist kanonisch (Wort-Blacklist §9, keine Ranking- oder
Wirkversprechen). Chat mit Leonie: Du-Form, Deutsch.

## A) Export: Post als Word-Dokument

1. **Post bestimmen:** `python3 tools/blog-lektorat/export_post.py --list`
   zeigt die Slugs. Nennt Leonie Titel oder Nummer, den passenden Slug
   zuordnen und kurz bestätigen lassen, wenn es nicht eindeutig ist.
2. **Stand holen:** `git fetch origin main`, bei Rückstand
   `git merge --ff-only origin/main`. Nie mit einem alten Stand exportieren.
3. **Einmalig pro Session Toolkit vorbereiten:** Kopie von
   `strategie/tools/docx-layout/` (`md2docx_konzept.js`, `prep.py`,
   `brand-layout.js`) in den Scratchpad legen und dort `npm init -y` und
   `npm install docx` ausführen. So bleibt das Repo sauber.
4. **Exportieren und bauen** (Pfade im Scratchpad):
   ```bash
   python3 tools/blog-lektorat/export_post.py <slug> <out>/post.md [--check-links]
   python3 <toolkit>/prep.py <out>/post.md <out>/post.prepped.md
   DOCX_FOOTER_TEXT="Entwurf zur Prüfung · leoniekaiser.com · Seite " \
     node <toolkit>/md2docx_konzept.js <out>/post.prepped.md <out>/<slug>.docx
   ```
   `DOCX_FOOTER_TEXT` ist wichtig: ohne den Wert steht in der Fußzeile der
   Silicon-Sampling-Hinweis.
5. **Bereitstellen:** die `.docx` mit SendUserFile an Leonie schicken.
   In 2–3 Sätzen sagen: Titel, Stand (`lastmod`), Anzahl Links. Das Dokument
   gehört nicht ins Repo (nicht committen).
6. **Links:** `--check-links` meldet je Link „OK" oder „nicht prüfbar". Von
   der Cloud-Umgebung aus sind manche Hosts gesperrt. „Nicht prüfbar" heißt
   nie „kaputt". Leonie die Liste zeigen und sagen, welche sie selbst im
   Browser öffnen soll. Nie raten, nie Links erfinden.

## B) Import: Änderungsliste einarbeiten

Leonie fügt eine Liste ein, meist im Muster „Aktuell: … / Besser: …".

1. **Zerlegen:** jede Änderung in *Stelle*, *alt* (genauer Text), *neu*.
2. **Treffer prüfen:** Der alte Text muss in der Post-Datei **genau einmal**
   vorkommen (`grep -n`). Kein Treffer oder mehrere: nicht raten, die Stelle
   zeigen und nachfragen. Typografie beachten („ …" vs. "…").
3. **Tabelle zeigen:** Nr., Stelle, alt → neu, Treffer ja/nein. Dazu
   Auffälligkeiten melden, zum Beispiel Änderungen, die Absolutheit,
   Rechts- oder Wirkversprechen berühren (AGENTS.md).
4. **Auf Leonies Ja warten.** Dann mit Edit einarbeiten, kleine Bursts, nur
   diese eine Datei pro Post.
5. **Front-Matter:** `lastmod` nur anpassen, wenn der Post live ist und die
   bisherigen Live-Updates das auch taten (kurz in
   `git log -p -- <datei>` nachsehen).
6. **Build-Check:** `hugo --source src/growthtogether.at --minify
   --buildFuture` muss durchlaufen.
7. **Committen:** `git add <diese Datei>`, Commit-Text im bisherigen Stil
   („Post #N: <Thema> (live-Update)").
8. **Push nur nach Leonies ausdrücklichem Ja** und über den Skill
   `deploy-pages`. Ein Push auf `main` mit Änderungen unter
   `src/growthtogether.at/**` löst den Live-Build aus.

## Besondere Hinweise

- Betrifft eine Änderung EU-AI-Act- oder DSGVO-Aussagen (vor allem Stichtage),
  Leonie auf `strategie/chatbot-wissensbasis.txt` hinweisen (siehe CLAUDE.md).
- Keine neuen Quellen, Zahlen oder Links einfügen, die Leonie nicht geliefert
  oder bestätigt hat. Ist etwas nicht belegbar, im Bericht als offen markieren.
- Journal-Posts, die erst veröffentlicht werden, laufen über die
  Notify-Schiene (GitHub-Issue `journal-live`). Diese nie umgehen.
