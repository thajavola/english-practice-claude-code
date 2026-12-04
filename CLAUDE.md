# Dossier « pratique de l'anglais »

Correction de l'anglais dicté dans Claude Code (règle dans `~/.claude/CLAUDE.md`,
hook `hooks/dire-correction.py`), et leçon du soir.

- `parler.py` : dit une phrase à voix haute (macOS, Windows ou Linux) ;
- `.voix`, `.voix-fr` (facultatifs) : nom de la voix anglaise, française, à imposer ;
- `erreurs.md` : le carnet des corrections, rempli par le hook ;
- `SOIR.md` : la procédure de la leçon du soir. Quand l'utilisateur dit « Evening lesson »
  (ou « leçon du soir »), suivre SOIR.md à la lettre ;
- `donnees.js` + `soir.html` : la page « Ma leçon du soir » (niveau CECR + évolution + leçon).

Principe : la leçon est lancée par l'utilisateur, faite sur SES erreurs du jour, refaite si
l'erreur revient le lendemain, adaptée à son niveau CECR du jour (un diagnostic, pas un malus),
et la page montre son évolution. Rien d'automatique.

Application web : `docker-compose.yml` + `app/` = une base PostgreSQL (volume Docker)
et une page sur http://localhost:8080 (évolution et leçon du soir ; la pratique se fait dans Claude Code).
Les fichiers restent la référence : la page les lit en lecture seule et les réimporte dès qu'ils
changent. Lancer : `docker compose up -d --build`.

Installation guidée : quand on te demande d'installer le programme, suivre `INSTALLER.md`.
Mise à jour : quand on te demande de vérifier une mise à jour, suivre « Mise à jour » dans `INSTALLER.md`.
