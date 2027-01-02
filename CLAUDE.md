# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

Hugo static-site for **Leonie Kaiser — KI & Digitalisierung** (live: leoniekaiser.com).

- Hugo project root: `src/growthtogether.at/`
- Live deployment: **GitHub Pages** (`.github/workflows/deploy-pages.yml`) on the **leoniekaiser.com** custom domain via `static/CNAME`. After client sign-off the DNS is moved to **leoniekaiser.com**.
- **Full documentation: [docs/readme.md](docs/readme.md)** and **[ONBOARDING.md](ONBOARDING.md)** for Leonie's local Claude-Code workflow.

Hugo **v0.123+ extended** required.

## Site shape

Marketing site with anchor-based home + standalone pages. The home builder is `layouts/_default/home.html`, today rendering content from `content/_index.md` front-matter and inline markup. Standalone pages backed by `layouts/<slug>/single.html` keyed by `type:` in the content front-matter:

- `/ueber-mich/`, `/faq/`, `/impressum/`, `/datenschutz/` (originals)
- `/referenzen/` (Phase 3, type `referenzen`)
- `/eu-ai-act/` (Phase 3 Authority-Pillar, type `eu-ai-act`)
- `/journal/` + `/journal/<slug>/` (Phase 3 Blog, layouts under `layouts/journal/`)
- `/ki-fuer-<branche>/` (Phase 3 Programmatic, type `branche`, data in `data/branchen.yaml`)

**Brand-Voice-Guard:** `AGENTS.md` ist kanonisch für alle KI-Assistenten, die Texte schreiben. Bei Konflikt: AGENTS.md > sonstiges.

No content collections, no taxonomies. Single-author, single-language (de-AT). Voice: **Sie-Form** (B2B KI-Beratung).

## Sprachregelung (wichtig)

- **In Texten für die Website (alles in `content/`, `data/`, sichtbare Strings): konsequent Sie-Form**, B2B-Zielgruppe „Martina". Brand Voice in `AGENTS.md` ist kanonisch.
- **Im Chat mit Leonie selbst: Du-Form, Deutsch.** Sie ist die Site-Inhaberin, kennt KI als Anwenderin, aber ist keine Entwicklerin. Erklär kurz was du vorhast, frag bei größeren Sachen nach, halte Commits klein und sprechend.

FAQ accordion + category filter (`Alle / KI-Strategie / Kosten / EU AI Act & DSGVO / Tools & Technik / Zusammenarbeit`) live in `layouts/faq/single.html` + `partials/scripts.html`.

Schema.org JSON-LD `@graph` in `partials/schema.html`: Person + Organization + Service + FAQPage + AggregateRating + Reviews + BreadcrumbList + AboutPage + ContactPage + WebSite + Speakable. AI/GEO file at `static/llms.txt`; AI bots explicitly allowed in `layouts/robots.txt` (generiert, nicht statisch).

## Brand tokens (Quelle der Wahrheit: `assets/css/brand.css`, `:root`)

| Token | Value | Use |
|---|---|---|
| `--teal-d` | `#086584` | Primär: Links, Überschriften-Akzente (Hover `#064e65`) |
| `--teal` | `#5FA2A0` | Sekundär: Grafiken, Verläufe, Hover-Rahmen (nicht für Text) |
| `--gold` | `#CF982B` | Akzent: Linien, Icons, Sterne (nicht für Text auf Hell) |
| `--gold-text` | `#8A5F0A` | Gold als Textfarbe auf hellem Grund (Labels `.slabel`) |
| `--goldl` | `#F1C50E` | Sparsame Highlights |
| `--lgreen` / `--bg` | `#EDF7F2` | Weiche Sektionen, Hero-Hintergrund |
| `--lblue` | `#E7F4F4` | Highlights, Karten |
| `--beige` | `#FAF0E9` | Seitenhintergrund |
| `--gray` | `#333333` | Dunkle Sektion (`.sec-dark`) |
| `--text` | `#1c1c1c` | Fließtext |
| `--muted` | `#5a5a5a` | Sekundärtext |
| `--faint` | `#6f6f6f` | Hinweise (WCAG AA, vorher `#9a9a9a`) |
| `--divider` / `--border` | `#ddd8d0` / `#ccc8bf` | Trennlinien, Rahmen |
| Plum (Override, hartcodiert) | `#530049` | **Alle Buttons/CTAs**, Promo-Karte (Hover `#3a0033`, hell `#6a2070`) |

Rollen: Petrol = Orientierung, Aubergine = nur Aktionen, Gold = sparsamer Akzent. Brand-Überblick als PDF: `strategie/brand-overview/`.

Fonts: **Cabinet Grotesk** (display, self-hosted) + **Satoshi** (UI, self-hosted) — DSGVO-konform, no Google Fonts.

## Commands

Run from repo root:

```bash
hugo server --source src/growthtogether.at -D       # dev server with drafts
hugo --source src/growthtogether.at --minify        # production build
```

## Working patterns — MANDATORY

### Stepwise execution (always enforced)

Every session follows [`hugo-stepwise-execution`](.claude/skills/hugo-plan/references/hugo-stepwise-execution.md):

1. Restate understanding of the request and plan **before** any action.
2. Small sequential patches — max 3–5 file changes per burst.
3. After each burst, **report what landed on disk** before proposing the next step.
4. Only do what was explicitly asked — no speculative work.
5. Discovered drift → report as next step, never silently expand the current one.
6. Broken file → fix it first before combining with broader cleanup.

### hugo-plan — use when scope is unclear or wide

Invoke `/hugo-plan` when a request touches 3+ files across concerns, needs design before coding, or the user asks "how should we approach…". Plan is signed off before implementation starts.

### hugo-learn — use after sessions

Invoke `/hugo-learn` after significant work to capture learnings (`reflect`, `update docs`, `sync context`) and keep `docs/` current.

## Repository conventions

- **Branch-Strategie: direkt auf `main` pushen.** Kein Feature-Branch, kein PR — außer Leonie sagt explizit etwas anderes.
- **Never `git add -A` / `git add .` / `git add --all` / `git add *`** — always specify files explicitly.
- **Never deploy without explicit go-ahead** — live site is a paying client (Leonie Kaiser, leoniekaiser.com).
- **Live domain:** `leoniekaiser.com` (not just a vanity URL — actual live host. Source dir intentionally still named src/growthtogether.at; do not rename).
- **Image pipeline first:** all source images in `assets/images/`. The `partials/picture.html` partial generates WebP + responsive srcset at build time. Avoid pre-rendered pairs in `static/`.
- **Single CSS file:** `assets/css/brand.css` is the only stylesheet. Auto-fingerprinted + SRI in prod via `partials/head.html`.
- **JSON-LD via `dict` + `jsonify`:** never string templates. See `partials/schema.html`.
- **Single-language:** de-AT only. No i18n setup needed unless the client explicitly asks.

## Related projects

- `aeshilion/superleague-hugo` — the reference repository this site mirrors. Look there first for pattern questions.
- `kobra-knowledge/alexander/working-method.md` — captured Alexander conventions.
- `kobra-knowledge/alexander/leonie-current-state.md` — Phase 0 recon notes.

## Knowledge capture — proaktiv schreiben

Bei substanziellen Erkenntnissen **selbst commiten + pushen**, kurz melden. Drei Ziele:

- **Diese CLAUDE.md / `docs/`** → Hugo-Patterns, Brand-Token-Updates, KAS-rsync-Quirks, self-hosted-Fonts-Lessons, partials/picture.html-Edge-Cases.
- **`kobra-knowledge/alexander/`** (`working-method.md`, `leonie-current-state.md`) → Alexander-Reviews, übernommene/abgelehnte Patterns mit Mail-Datum, Phase-Übergänge.
- **`eap-knowledge`** → Pricing/Hugo-Setup-Erfahrung wenn projektübergreifend relevant (Vergleich SuperLeague vs Leonie).

Trigger: Hugo-Bug der >30min gefressen hat, Alexander-Mail mit Pattern-Empfehlung, Branding-Update von Leonie, KAS-Deploy-Issue. Nicht: CSS-Tweaks, Tippfehler.

## Notes-Repo: `../leonie-knowledge/`

Neben diesem Site-Repo liegt ein zweites Repo `leonie-knowledge` (GitHub:
`leonie23kaiser/leonie-knowledge`). Das ist Leonies persönliches Notiz- und
Wissens-Archiv — kein Code, nur Markdown.

Struktur:
- `notes/raw/YYYY-MM-DD-slug.md` → Roh-Einwürfe (Claude schreibt hier rein)
- `notes/wiki/` → kondensiertes Wissen (entsteht durch „compile wiki")
- `CLAUDE.md` im Notes-Repo erklärt Format + DSGVO-Regeln

**Wann ins Notes-Repo schreiben:**
- Strategische Überlegung zu Positionierung, Zielgruppe, Pricing
- Beobachtung aus Kundengesprächen, die sich auf andere Kunden übertragen lässt
- Gelerntes Pattern (Tool, Technik, Workflow) das über dieses Projekt hinaus
  nützlich ist
- Recherche-Ergebnis, das Leonie später wieder brauchen wird

**Wann NICHT:**
- Site-spezifische Tech-Lessons → die gehören in diese `CLAUDE.md`
- Kundennamen, Klardaten, sensible Infos → DSGVO-Regel im Notes-Repo lesen
- Tagesgeschäft-Kram, Tippfehler-Fixes

**Workflow:**
1. Markdown nach `../leonie-knowledge/notes/raw/<datum>-<slug>.md` schreiben
2. Header: `# Titel`, `**Captured:** <Datum>`, `**Tags:** [...]`
3. `cd ../leonie-knowledge && git add notes/raw/<file> && git commit -m "raw: <slug>" && git push`
4. Kurz an Leonie melden: „hab eine Notiz zu X angelegt, compile wiki bei
   Gelegenheit"

**Lesen / Suchen:**
```
grep -ri "<Begriff>" ../leonie-knowledge/notes/
```

**Compile bleibt manuell** — Leonie sagt „compile wiki", dann verdichtet Claude
die raw-Files in `notes/wiki/`. Niemals direkt in `wiki/` schreiben.


## HITL-Notification (Journal)

Deploy-Workflow (`.github/workflows/deploy-pages.yml`) erzeugt nach jedem Cron-Build
(Di 08:00 UTC, `--buildFuture`) ein GitHub-Issue pro neu live gegangenem
Journal-Post (Label `journal-live`, Assignee `leonie23kaiser`). Pipelines, die
Kunden-sichtbare Posts publishen, müssen diese Notify-Schiene benutzen — niemals
stilles Auto-Publish.

## Chatbot-Wissensbasis synchron halten

`strategie/chatbot-wissensbasis.txt` ist die Frage-Antwort-Datei für den Chatbot (Upload in Chatbase). Sie spiegelt Aussagen der Website. **Ändert eine Session einen der folgenden Datenpunkte auf der Website, Leonie ausdrücklich darauf hinweisen, dass die Datei (und ggf. Chatbase) angepasst werden muss, und die Änderung anbieten:**

- Preise und Pakete (`content/faq.md`, `llms.txt`, Leistungsseiten); Preise sind brutto
- Leistungsbereiche und Inhalte (`data/branchen.yaml`)
- Potenzialanalyse (Dauer, Ablauf) und Calendly-Link
- Kontakt (E-Mail, Telefon)
- EU-AI-Act- und DSGVO-Aussagen, vor allem Stichtage (`content/eu-ai-act/`, `content/dsgvo/`)
- Über-mich-Daten (Erfahrung, selbstständig seit, Sprachen, Zertifizierung)
- Zielgruppe und Ausschlüsse (`AGENTS.md`)

Der System-Prompt im Chatbase-Feld (max. 2000 Zeichen) liegt nicht im Repo; Änderungen an Brand Voice oder Guardrails (`AGENTS.md`) ebenfalls melden.

---

## Offene Punkte → Asana (ab 25.12.2026, ergänzt 27.12.2026)

- Leonies einzige To-do-Liste ist **Asana**. Offene Punkte, die sie nicht sofort erledigt, werden Asana-Aufgaben.
- Ablauf: zuerst die Liste mit Datumsvorschlägen und Zeitschätzung zeigen, nach Leonies Freigabe anlegen.
- Pro Hauptaufgabe: Leonie zugewiesen (`me`); Beschreibung = was genau zu tun ist + `Quelle: <Repo/Session>` + Link zum aktuellen Chat, den Claude selbst einfügt. Lässt er sich nicht ermitteln: Leonie danach fragen, nie erfinden.
- **Zeitschätzung im Namen** (ihr Asana-Tarif hat kein Zeitfeld): `<Aufgabe> · ~20 Min`, Stufen 10/20/30/45/60/90 Min, darüber in Stunden (`· ~2 h`); nicht schätzbar: `· ? Min`. Hauptaufgabe = Summe der Unteraufgaben, jede Unteraufgabe mit eigener Schätzung.
- **Zusammengehöriges bündeln:** ein Thema = eine Hauptaufgabe, die Schritte als Unteraufgaben. Unteraufgaben **ohne Zuständige, aber mit eigenem Datum** (Entscheidung 28.12.2026; ohne Zuständige erscheinen sie nicht einzeln in „Meine Aufgaben“, der Tagesplan liest sie über die Hauptaufgabe). Nur trennen, wenn Schritte in verschiedene Wochen fallen („Teil 1“, „Teil 2“). Ausnahme: ⏰-Aufgaben bleiben eigene Hauptaufgaben.
- **Unteraufgaben in Datumsreihenfolge, Abhängigkeiten zuerst (Entscheidung 31.12.2026):** Unteraufgaben in der Reihenfolge anlegen, in der sie zu tun sind (früheste oben); stimmt die Reihenfolge nicht, sortiert der Tagesplan sie täglich still nach Datum (Entscheidung 02.01.2027; Weg: Unteraufgaben mit parent null lösen und einzeln in umgekehrter Reihenfolge wieder einhängen, eingehängt wird immer oben). Jede Unteraufgabe bekommt ein Datum. Schritte, auf denen eine Planung aufbaut (Jahres-, Quartals-, Monats- oder Wochenplanung, Asana-Abgleich), nie hinter diese Planung legen, vor allem nie hinter das Weekly Review am Sonntag.
- **Hinweise in die Beschreibung, nicht in Kommentare (Entscheidung 02.01.2027):** Ergänzungen, Ideen, Fragen oder Korrekturen zu einem Schritt schreibt Claude in die Beschreibung der passenden Unteraufgabe (oder der Hauptaufgabe, wenn sie das Ganze betreffen), nicht als Kommentar. Offene Ideen mit „💡 Offene Idee (<Datum>, noch nicht entschieden)“ und wann zu entscheiden; Überholtes mit „⚠️ überholt durch …“ kennzeichnen statt löschen. Kommentare nur für Protokoll und Verlauf (zB „Neue Events, Stand …“). Der Tagesplan meldet Kommentare an heutigen Aufgaben mit „💬“.
- **AInauten-Trainings und Deep Dives:** immer mit `· ~2 h` schätzen (Entscheidung 31.12.2026).
- **Samstag (Entscheidung 31.12.2026):** Beim Planen keine großen Aufgaben von vornherein auf den Samstag legen. Sagt Leonie aber „schieb das auf Samstag“ (weil unter der Woche etwas dazwischenkommt), dann schieben, ohne Diskussion. Höchstens ein kurzer Hinweis, wenn der Samstag dadurch sehr voll wird (zB „Am Samstag stehen jetzt ~8 h an, ist das zu viel?“). Was auf einem Samstag liegt, nie eigenmächtig wegschieben.
- **Aufgabe klingt wie eine Aufgabe, erledigt erst mit Ergebnis (Entscheidung 30.12.2026):** Aufgaben (auch Hauptaufgaben) heißen wie eine Tätigkeit, nicht wie ein Ergebnis (zB „Asana mit Plan 2027 abgleichen“, „Zertifikat anfordern“, nicht „Asana passt zu …“). Hängt das Endergebnis von anderen ab, ist der letzte Schritt das fertige Resultat („Ergebnis ist da und stimmt“, Datum ca. eine Woche nach dem eigenen Schritt), zB GISA-Antrag: mit WKO sprechen → Formular ausfüllen → Mail schicken → „GISA-Zahl ist da“. Erledigt ist die Hauptaufgabe erst, wenn das Ergebnis da ist. Kommt nichts: nachhaken, Datum verschieben, nicht abhaken. Gilt immer, für alle Repos und Chats.
- **Tagesplanung:** Nennt Leonie ihre verfügbare Zeit, pro Stunde 50 Min Arbeit + 10 Min Pause rechnen und davon höchstens ~80 % verplanen (Rest Puffer). Lieber weniger Themen pro Tag, kein Hin- und Herspringen.
- **Jede Hauptaufgabe einem Projekt zuordnen:** Business, Priority Pad, Private Projects, Website, KI Consulting oder Marketing. Seit 02.01.2027 gibt es kein eigenes Projekt „KI Training“ mehr: KI-Trainings (Lehrgang, AInauten, Deep Dives, Community) kommen in KI Consulting, Abschnitt „Weiterbildung“; Business-Trainings in Business, Abschnitt „Weiterbildung“. Alle Abschnitte sind deutsch benannt (zB Business: Unternehmen & Recht, Finanzen & Steuern, Systeme & Tools, Weiterbildung, Planung & Rückblick, Parkplatz); neue Aufgaben in den passenden Abschnitt legen. Jedes Projekt hat unten einen Abschnitt „Parkplatz“ für Dinge ohne Datum, die gerade nicht am Radar sind (Sichtung im Monthly Review). Unteraufgaben brauchen kein Projekt. Ist das Projekt nicht eindeutig, Leonie fragen, nicht raten.
- Fälligkeit realistisch verteilen (nicht alles in diese Woche).
- Zeitkritisch (Behördenfrist, muss genau an diesem Tag passieren): Asana-Tag `deadline`. Der Connector kann keine Tags setzen: den Namen mit „⏰ “ beginnen und Leonie sagen, bei welchen Aufgaben sie den Tag setzen soll.
- Jede ⏰-Aufgabe zusätzlich in Leonies Google Calendar eintragen, im Kalender **„Fristen“** (ID `5d605ab96ff8f0cbe690376df8662d8ae072f86961d21088fa68203955866799@group.calendar.google.com`; die Farbe kommt vom Kalender, keine eigene colorId setzen): Ganztagstermin, Titel „📌 Frist: <Aufgabe>“, Datum = Fälligkeit, Verfügbarkeit „frei“, Link zur Asana-Aufgabe in der Beschreibung. Ändert sich die Fälligkeit, den Termin mitziehen; wird die Aufgabe in Asana erledigt, den Termin löschen. Abgehakt wird nur in Asana. Ausnahme: „⏰ Tokenmaxxing“ (wöchentlich) kommt nicht in den Kalender. Klappt der Eintrag nicht, Leonie das einmal sagen.
- Abschluss immer mit dem Satz: „✅ Alle offenen Punkte aus diesem Thread sind in Asana angelegt.“ und der Liste (Name mit Zeit, Datum, ⏰).
- Ist danach nichts mehr offen, als letzte Zeile das Suchwort `#thread-erledigt`.
- `offene-punkte.md` im Repo `lk-business` ist seit 31.12.2026 gelöscht (Altliste aufgelöst, alles steht in Asana). Nicht neu anlegen.

