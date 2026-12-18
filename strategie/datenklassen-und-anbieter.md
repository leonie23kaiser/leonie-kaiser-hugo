# Datenklassen, Betriebsstufen & Architektur-Muster

*Referenz-Dokument zu `brand_data.md` Methodik Schritt 2 („Strategie & Roadmap") und
`strategie-konzept.md` Kap. 3 („Rechtlicher Rahmen Österreich"). Quelle: Umsetzungsleitfaden
Track A Gesundheitspraxen (Angebots-Check-Begleitdokument) + Klärung vom 12.12.2026. Stand:
2026-12-18. Keine Rechtsberatung.*

## Drei unabhängige Achsen

Der Umsetzungsleitfaden denkt Datenklasse, Anbieter und technisches Muster oft in einem
Atemzug — das sind aber **drei getrennte Entscheidungen**, die je Prozess einzeln getroffen
werden:

1. **Datenklasse** — was für Daten sind das.
2. **Betriebsstufe / Anbieter** — wer verarbeitet die Daten, unter welchen vertraglichen
   und technischen Bedingungen.
3. **Architektur-Muster** — wie der Datenfluss technisch aussieht.

## 1 · Datenklassen

| Klasse | Beispiel |
|---|---|
| 1 — öffentlich | Website-Texte, allgemeine Infos |
| 2 — intern | interne Abläufe, nicht personenbezogen |
| 3 — personenbezogen | Name, Kontakt, Terminhistorie |
| 4 — besonders schützenswert | Gesundheitsdaten (Art. 9 DSGVO) — bei Praxen fast immer der
Normalfall, sobald es um Behandlung/Diagnose geht |

## 2 · Betriebsstufen (wer/wo verarbeitet)

| Stufe | Beschreibung | Für welche Klasse geeignet |
|---|---|---|
| 1 | Verbraucher-Abo (privater ChatGPT-Tarif etc.) | nur Klasse 1–2, nie mit Praxisdaten |
| 2 | Geschäftstarif/API mit AV-Vertrag | Klasse 2–3 |
| 3 | Hyperscaler, EU-Region | Klasse 3, mit Einschränkungen |
| 4 | **Europäischer Anbieter** — EU-Sitz (nicht nur EU-Server-Standort), AV-Vertrag,
    Zertifizierungen, vertraglich für besondere Kategorien/Gesundheitsdaten geeignet.
    Prüf-Kandidat: **Langdock** (deutsche Enterprise-KI-Plattform, Berlin, Hosting
    standardmäßig auf Azure in der EU, ISO 27001, SOC 2 Type II — nicht verifiziert,
    vor Einsatz direkt beim Anbieter gegenprüfen). | Klasse 4 |
| 5 | Eigener Betrieb — Daten verlassen die Praxis nie | Klasse 4, wenn kein Stufe-4-Anbieter
    infrage kommt oder gewünscht ist |

Entscheidend bei Stufe 4 ist **nicht nur der Server-Standort, sondern auch der
Unternehmenssitz** des Anbieters (Stichwort US Cloud Act) und die Vertragslage (AV-Vertrag,
der Verarbeitung besonderer Kategorien ausdrücklich abdeckt).

## 3 · Architektur-Muster (wie der Datenfluss technisch aussieht)

| Muster | Beschreibung | Rolle von n8n/Langdock |
|---|---|---|
| A — direkt in der Cloud | Daten gehen direkt an den Modell-Anbieter | — |
| B — Schutzschicht/Pseudonymisierung | Daten werden vor dem Absenden entschärft
    (Namen/Identifikatoren ersetzt) | Pseudonymisierung ist eine **Technik**, kein Tool |
| C — Gateway/Hybrid | ein Orchestrierungs-Layer entscheidet, routet, protokolliert,
    kann Pseudonymisierung als einen Schritt enthalten | **n8n** übernimmt hier die
    Orchestrierungs-Rolle — es ist ein No-Code-Workflow-Tool, keine KI-Plattform |
| D — alles im Haus | nichts verlässt die Praxis | lokale Installation, kein Cloud-Anbieter
    nötig |

**Pseudonymisierung (Muster B) und Gateway (Muster C) sind nicht dasselbe:**
Pseudonymisierung ist eine Datenveränderung vor dem Versand; der Gateway ist die
übergeordnete Orchestrierung, die Pseudonymisierung als einen von mehreren Schritten
enthalten *kann*, aber nicht muss.

**n8n und Langdock sind nicht austauschbar:** n8n orchestriert Abläufe (Muster C), Langdock
ist ein möglicher Stufe-4-**Anbieter**/Modell-Zugang. Sie lassen sich kombinieren — n8n ruft
bei Bedarf Langdock statt direkt OpenAI als Modell-Zugang auf.

## Faustregel je Datenklasse

- **Klasse 3:** Pseudonymisierung (Muster B) reicht meist als eigenständiger Schutz,
  unabhängig vom Anbieter-Sitz.
- **Klasse 4:** Pseudonymisierung allein reicht wegen des Re-Identifikations-Risikos in der
  Regel **nicht**. Zusätzlich nötig: ein echter Stufe-4-Anbieter (EU-Sitz, AV-Vertrag, für
  besondere Kategorien geeignet) **oder** eine rein lokale Lösung (Muster D).

## Vorgehen je Projekt

1. Datenklasse je Prozess bestimmen (Methodik Schritt 2).
2. Passende Betriebsstufe wählen — so weit oben wie die Daten erlauben, so weit unten wie
   nötig.
3. Architektur-Muster danach festlegen, nicht umgekehrt.
4. Alles schriftlich in der Projektakte festhalten (siehe `brand_data.md` Methodik,
   Abschnitt C).
