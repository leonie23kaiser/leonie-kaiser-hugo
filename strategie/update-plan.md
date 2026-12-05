# Aktualisierungs-Plan — wann was aktualisieren

*Damit die Strategie-Dateien lebendig bleiben statt zu veralten. Zwei Auslöser-Typen:
**Ereignis** (nach Kunden/Pilots/Potenzialanalysen) und **Zeit** (Kalender). Direkt in Asana
übertragbar (unten eine fertige Task-Liste). Kein neues Silicon Sampling geplant — Validierung
läuft laufend über echte Erstgesprächs-Daten. Stand: 2026-07-24.*

## Auf einen Blick: lebendig vs. stabil

| Datei | Typ | Rhythmus |
|---|---|---|
| Testimonial- & Wirkungs-Tracker (xlsx) | **lebendig** | bei jedem Kunden |
| `story_bank.md` (Belege + Copy), `brand_data.md` | **lebendig** | nach jedem echten Fall |
| Website (`content/`) | **lebendig** | Website-Schritt + nach 1. Fällen |
| `brand_position.md`, `AGENTS.md`, `strategie-konzept.md` | halb-stabil | quartalsweise Review |
| `silicon-sampling.md` (Rohdaten) | **Record** | nicht editieren, **keine neue Studie** — wird laufend durch echte Marktforschungsdaten aus den Potenzialanalysen validiert |
| `audits.md` | Audit | alle 90 Tage |

---

## Ereignis-getriggert (das Wichtigste für dich)

### ▶ Bei JEDER Potenzialanalyse/Erstgespräch
- **Marktforschungsdaten erfassen:** Segment, Kern-Schmerz, Zahlungsbereitschaft-Signal,
  Datenschutz-Bedenken, Offenheit KI, Buchung ja/nein — in der Erstgespräche-Vorlage (Excel).
  **Ersetzt eine erneute Silicon-Sampling-Studie:** Statt die synthetische Marktforschung neu
  laufen zu lassen, wird sie so laufend mit echten Daten unterfüttert/korrigiert.
  Getrennt vom kundenseitigen Tool führen, keine Patienten-/Gesundheitsdaten erfassen.

### ▶ Nach JEDEM Kunden/Pilot
- **Tracker füllen:** Vorher/Nachher-Stunden, automatisierte Prozesse, Tage bis Quick-Win,
  O-Ton, Einwilligung. **Wichtig: Ausgangswert schon beim Projektstart messen** (sonst
  fehlt die Vergleichszahl).

### ▶ Nach dem 1. echten Pilot
- `story_bank.md`: die passende `[VORLAGE]` → `[ECHT]` umstellen, echte Zahl + O-Ton einsetzen;
  in der Spiegelgeschichten-Copy die Studien-Zeile durch die **echte Kundenzahl** ersetzen.
- `brand_data.md`: den Fall in die Story Bank aufnehmen.
- Website: erste echte Referenz einbauen (im Website-Schritt).

### ▶ Nach 3–5 echten Fällen
- `brand_data.md` → „Belegbare Aussagen": echte Durchschnittswerte („im Schnitt X Std/Woche").
- Website: Case Studies + Zahlen sichtbar machen.
- (Die Audit-Scores steigen dann automatisch — prüfen beim 90-Tage-Termin.)

### ▶ Nach 8–10 bewerteten Tools
- „Hebel-vs-Hype"-Index in `brand_data.md` als eigenes Ergebnis festhalten; 1 LinkedIn-/
  Blog-Beitrag dazu (starker Citation-Magnet).

---

## Zeit-getriggert (Kalender)

- **Wöchentlich:** 1 LinkedIn-Post, der *eine* Position schärft (Start: Empfehlungs-Story A).
- **Monatlich:** Tracker sichten, neue Stories ins Format gießen, kurzer Konsistenz-Check.
- **90 Tage — Termin 2026-09-30:** `audits.md` neu durchführen (Trust + Citation),
  Ziel-Scores prüfen (Trust: Auth 8 / Logic 7 / Emp 9 · Citation: 3→7).
- **Quartalsweise:** Passt Positionierung/Zielgruppe noch? `brand_position.md`, `AGENTS.md`,
  `strategie-konzept.md` kurz gegenlesen — anhand der inzwischen gesammelten echten
  Erstgesprächs-Daten, nicht anhand einer neuen synthetischen Studie.

---

## Validierungs-Meilenstein (weil die Studie synthetisch ist)

Die Silicon-Sampling-Daten sind **Hypothesen (synthetisch, ESOMAR)** — bis du sie mit echten
Menschen prüfst. **Keine neue Silicon-Sampling-Studie** dafür — stattdessen sammelst du die
Validierung **laufend nebenbei** bei jeder Potenzialanalyse (siehe „Bei JEDER
Potenzialanalyse/Erstgespräch" oben).

- **Laufend ab sofort:** jedes Erstgespräch in der Vorlage erfassen (Segment, Kern-Schmerz,
  Zahlungsbereitschaft, Datenschutz-Bedenken, Offenheit, Buchung).
- **Nach den ersten ~5–10 echten Kunden:** die gesammelten Erstgesprächs-Daten gegen die
  Befunde in `silicon-sampling.md` halten und dort bestätigen/korrigieren. Danach sind deine
  Aussagen **real belegt**, nicht mehr „synthetisch". Bis dahin: immer als synthetisch
  kennzeichnen.

---

## Aus dem Änderungsauftrag 05.12.2026 (einmalig, mit Termin)

*Nach Leonies Entscheidungen zu Punkten 2.2/2.3/2.6/4 des Transfer-Dokuments. Teil A ist
bereits umgesetzt (Feature-Branch, wartet auf Review/Merge). Diese Liste ist für die noch
offenen, terminierten Folgeschritte.*

| Aufgabe | Fällig | Notiz |
|---|---|---|
| Teil B (Impressum/Gewerbe) live schalten | **15.12.2026** | liegt vorbereitet auf dem Feature-Branch, separater Commit, noch nicht gemergt |
| GISA-Zahl aus neuem Auszug eintragen | bis 15.12.2026 | Platzhalter in `layouts/impressum/single.html` ersetzen |
| Klären: Handelsgewerbe zurücklegen oder zusätzlich behalten | bis 15.12.2026 | entscheidet, ob ein oder zwei Gewerbe im Impressum stehen (Kap. 6) |
| Google-Unternehmensprofil umstellen (Kategorie, Beschreibung) | ab Bestätigung Gewerbe | Vorlage in `google-business-profile.md`, von Leonie selbst live einzutragen |
| LinkedIn-Profil umstellen (Headline, Erfahrung, Services-Tags) | ab Bestätigung Gewerbe | Vorlage in `linkedin-profil.md`, von Leonie selbst live einzutragen |
| Preis der Schulung „KI sicher im Praxisalltag" festlegen | offen | bis dahin „Preis auf Anfrage" auf der Website (Kap. 6) |
| Teil C: Website auf Zertifizierungs-Abschluss umstellen | **nach Bestätigung ab 09.12.2026** | genauer Titel aus der Bestätigung nötig, siehe Kap. 6 — noch nicht begonnen |
| Content-Export-Skript bauen + laufen lassen | nach Teil A/B/C | `tools/content-export.py`, siehe Änderungsauftrag Kap. 5 |

---

## Asana-Task-Liste (copy-paste)

| Task | Auslöser / fällig | Notiz |
|---|---|---|
| Marktforschungsdaten erfassen (Erstgespräche-Vorlage) | **bei jeder Potenzialanalyse** | ersetzt neues Silicon Sampling |
| Ausgangswerte messen (beim Projektstart) | bei jedem neuen Kunden | die 3 Fragen → Tracker |
| Tracker füllen: Vorher/Nachher + O-Ton + Einwilligung | bei jedem Projektende | Fall-Typ: Ziel-Segment |
| 1. Pilot → Story echt machen | nach 1. Pilot | story_bank + brand_data |
| „Belegbare Aussagen" mit echten Zahlen | nach 3–5 Fällen | brand_data.md |
| Hebel-vs-Hype: 8–10 Tools bewerten | diesen Monat | Excel-Vorlage füllen |
| LinkedIn-Post (1 Position) | **wöchentlich** | Start: Empfehlungs-Story A |
| Tracker + Stories sichten, Konsistenz-Check | **monatlich** | 30 Min |
| Audits neu (Trust + Citation) | **2026-09-30** | `audits.md`, Ziel-Scores prüfen |
| Positionierung/Zielgruppe-Review | **quartalsweise** | brand_position / AGENTS / strategie-konzept |
| Validierung: Erstgesprächs-Daten gegen silicon-sampling.md halten | nach ~5–10 Kunden | real belegen statt neu erheben |
| Website-Texte aktualisieren | Website-Schritt + nach 1. Fällen | echte Stimme + echte Belege |

---

*Kurzregel: Alles, was mit „Beweis/Zahl" zu tun hat, ist **ereignis**-getrieben (kommt mit den
Kunden). Alles, was mit „Haltung/Voice" zu tun hat, ist **zeit**-getrieben (quartalsweise
gegenlesen). Die Audits sind der 90-Tage-Herzschlag.*
