---
name: geo-check
description: >-
  Geführter GEO-Check für leoniekaiser.com, alle zwei Wochen. Leonie startet
  ihn im Chat mit /geo-check, der Skill führt sie Schritt für Schritt durch:
  Stand holen, llms.txt / robots.txt / schema.html prüfen, 1–2 Stichproben,
  max. 5 Befunde, Umsetzung nur nach ihrem Ja. Use when: "geo-check",
  "GEO-Status", "wie stehen wir bei KI-Suchmaschinen", Asana-Aufgabe
  „GEO-Check starten".
---

# geo-check — geführter GEO-Check (alle 2 Wochen)

Dieser Skill ist der **Ablauf**. Die fachliche Arbeit macht der Sub-Agent
`geo-optimizer` (`.claude/agents/geo-optimizer.md`), der den Skill
`agentic-seo` (Referenz `ai-geo`) nutzt. Nichts davon neu herleiten.

**Regeln**

- Du-Form, Deutsch, kurz. Ein Schritt nach dem anderen, nach jedem Schritt
  melden, was gefunden wurde, und auf Leonies Antwort warten.
- Texte für die Website: Sie-Form, `AGENTS.md` ist kanonisch.
- Nur prüfen und vorschlagen. **Geändert wird nur nach Leonies Ja**, in
  kleinen Bursts (max. 3–5 Dateien), Dateien einzeln mit `git add <datei>`.
- Pushen nur über den Skill `deploy-pages` und nur nach Leonies Ja.
- Keine Ranking- oder Zitierversprechen (AGENTS.md §9).
- Keine Beträge, Kundennamen oder Kontodaten in Berichten.

## Ablauf

1. **Begrüßung und Stand:** Kurz sagen, was jetzt passiert (ca. 20–30 Min).
   `git fetch origin main`, auf aktuellem `main` arbeiten. Steht der lokale
   Stand dahinter, per `git merge --ff-only origin/main` holen.
2. **Status-Check:** `geo-optimizer` prüft `static/llms.txt`,
   `layouts/robots.txt` und `layouts/partials/schema.html` gegen den
   aktuellen Site-Stand (neue Posts, geänderte Leistungen oder Pakete seit
   dem letzten Lauf?). Ergebnis in 3–5 Sätzen berichten.
3. **Stichprobe:** 1–2 Journal-Posts oder Leistungsseiten auf AEO-Tauglichkeit
   und EEAT prüfen (klare Antwortstruktur, zitierfähige Absätze, Quellen bei
   Zahlen). Ergebnis berichten.
4. **Befunde:** Max. 5 Punkte, priorisiert, als Tabelle: Was, warum
   GEO-relevant, Aufwand (klein/mittel). Leonie fragen, welche sie
   umgesetzt haben möchte.
5. **Umsetzen (nur auf Ja):** Gewählte Punkte in kleinen Bursts. Nach jedem
   Burst zeigen, was auf der Platte gelandet ist. Betrifft eine Änderung
   Preise, Leistungen, Kontakt, Stichtage oder Über-mich-Daten, Leonie auf
   `strategie/chatbot-wissensbasis.txt` hinweisen (siehe CLAUDE.md).
6. **Push (nur auf Ja):** Über `deploy-pages`. Nie ohne Freigabe.
7. **Abschluss:** Drei Zeilen Fazit: was geprüft, was geändert, was als
   Nächstes ansteht. Leonie daran erinnern, die Asana-Aufgabe abzuhaken.
   Auf Wunsch das Ergebnis als kurzen Eintrag mit Datum in
   `strategie/audits.md` festhalten (vorher fragen).

## Wenn etwas hakt

- Konflikt oder unklare Lage: beide Fassungen zeigen und Leonie fragen, nie
  selbst entscheiden und nie überschreiben.
- Brand-Voice-Verstoß in `llms.txt` oder ein ähnlich trivialer Textfehler:
  trotzdem erst zeigen, dann ändern.
