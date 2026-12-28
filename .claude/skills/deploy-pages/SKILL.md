---
name: deploy-pages
description: >-
  Sicherer Push auf `main` für leoniekaiser.com (GitHub Pages). Holt zuerst den
  aktuellen Stand von `origin/main`, prüft, dass nichts überschrieben wird,
  baut die Seite zur Kontrolle und pusht erst nach Leonies ausdrücklichem Ja.
  Use when: "deploy", "live schalten", "auf main pushen", "veröffentlichen",
  "push", oder wenn eine Session auf einem alten Branch oder lokalen Stand
  arbeitet. Der alte Skill `hugo-deploy` beschreibt Azure und ist veraltet,
  für diese Seite gilt nur dieser Skill.
---

# deploy-pages — sicherer Push auf `main`

Live-Deploy ist **GitHub Pages**. Jeder Push auf `main`, der Dateien unter
`src/growthtogether.at/**` oder den Workflow ändert, löst den Live-Build aus
(`.github/workflows/deploy-pages.yml`). Siehe `docs/deploy.md`.

**Regeln, die immer gelten**

- Gearbeitet wird direkt auf `main` (CLAUDE.md). Kein Feature-Branch, kein PR,
  außer Leonie sagt es ausdrücklich anders.
- **Nie ohne ausdrückliches Ja von Leonie pushen**, wenn Website-Inhalte
  betroffen sind. Ihr „deploy" oder „pushen" gilt nur für die Änderungen, die
  sie gesehen hat.
- **Nie `--force`, nie `--force-with-lease` auf `main`.** Wird ein Push
  abgelehnt, holt man den Stand und führt zusammen, man überschreibt nie.
- Nie `git add -A`, `git add .` oder `git add *`. Dateien einzeln nennen.
- Du-Form im Chat, Sie-Form in Website-Texten.

## Ablauf

1. **Stand holen:** `git fetch origin main`.
2. **Lage zeigen:** `git status -sb` und
   `git log --oneline HEAD..origin/main` (was fehlt mir?) sowie
   `git log --oneline origin/main..HEAD` (was ist nur bei mir?).
   Leonie in 2–3 Sätzen sagen, wie es steht.
3. **Keine veraltete Basis:** Steht der lokale Branch hinter `origin/main`,
   die eigenen Änderungen auf den aktuellen Stand setzen
   (`git rebase origin/main` bei eigenen, noch nicht gepushten Commits, sonst
   `git merge origin/main`). Bei Konflikten **nicht** selbst entscheiden, wer
   „recht" hat: beide Fassungen zeigen und Leonie fragen.
4. **Nur eigene Dateien:** `git diff --stat origin/main` ansehen. Taucht dort
   eine Datei auf, die diese Session nicht angefasst hat, ist die Basis
   veraltet. Dann zurück zu Schritt 3.
5. **Build zur Kontrolle:**
   `hugo --source src/growthtogether.at --minify --buildFuture` muss ohne
   Fehler durchlaufen. Betrifft die Änderung nur `.claude/`, `docs/`,
   `strategie/` oder `tools/`, ist der Build trotzdem ein schneller Check,
   löst aber den Live-Build nicht aus (der Workflow läuft nur bei
   `src/growthtogether.at/**`).
6. **Freigabe einholen:** Änderungsliste (Datei, eine Zeile Beschreibung)
   zeigen und fragen, ob gepusht werden soll. Pro Änderung nur einmal fragen.
7. **Pushen:** `git push origin main`. Wird er abgelehnt: zurück zu Schritt 1.
8. **Bericht:** Commit-Hash nennen und sagen, ob ein Live-Build ausgelöst
   wurde. Den Lauf kann man unter *Actions* auf GitHub verfolgen.

## Journal-Posts

Kunden-sichtbare Journal-Posts gehen nur über die vorhandene Notify-Schiene
(GitHub-Issue mit Label `journal-live`), nie still. Den Notify-Job nicht
umgehen.

## Chatbot-Wissensbasis

Ändert die Session Preise, Leistungen, Kontakt, Stichtage zum EU AI Act oder
Über-mich-Daten, vor dem Push darauf hinweisen, dass
`strategie/chatbot-wissensbasis.txt` (und ggf. Chatbase) angepasst werden
muss (siehe CLAUDE.md).
