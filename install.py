#!/usr/bin/env python3
"""Installe la pratique de l'anglais dans Claude Code (macOS, Windows, Linux).

Usage, depuis le dossier du dépôt :
    macOS / Linux : python3 install.py
    Windows       : py install.py      (ou : python install.py)

Le script ne supprime rien :
  1. il crée erreurs.md et donnees.js à partir des modèles, s'ils n'existent pas ;
  2. il ajoute la règle de correction à la fin de ~/.claude/CLAUDE.md (une seule fois) ;
  3. il ajoute le hook de la voix dans ~/.claude/settings.json (une seule fois),
     après une copie de sauvegarde settings.json.avant-anglais.
~ est ton dossier personnel : /Users/toi (macOS), /home/toi (Linux),
C:\\Users\\toi (Windows).
"""
import json
import os
import shutil
import sys
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
CLAUDE = Path.home() / ".claude"
MARQUE = "Correction de mon anglais dicté"


def commande_hook():
    hook = (DOSSIER / "hooks" / "dire-correction.py").as_posix()
    if os.name == "nt":
        # Chemin complet de Python, avec des / : marche dans Git Bash, cmd et PowerShell.
        return '"%s" "%s"' % (Path(sys.executable).as_posix(), hook)
    return 'python3 "%s"' % hook


def main():
    CLAUDE.mkdir(exist_ok=True)

    # 1. Fichiers personnels
    for modele, fichier in (("erreurs.example.md", "erreurs.md"),
                            ("donnees.example.js", "donnees.js")):
        if not (DOSSIER / fichier).exists():
            shutil.copy(DOSSIER / modele, DOSSIER / fichier)
    print("1. Carnet et données : prêts dans", DOSSIER)

    # 2. Règle de correction
    claude_md = CLAUDE / "CLAUDE.md"
    actuel = claude_md.read_text(encoding="utf-8") if claude_md.exists() else ""
    if MARQUE in actuel:
        print("2. Règle de correction : déjà présente dans", claude_md)
    else:
        regle = (DOSSIER / "config" / "regle-claude.md").read_text(encoding="utf-8")
        sep = "\n" if actuel and not actuel.endswith("\n") else ""
        sep += "\n" if actuel else ""
        with open(claude_md, "a", encoding="utf-8") as f:
            f.write(sep + regle)
        print("2. Règle de correction : ajoutée à", claude_md)

    # 3. Hook de la voix
    reglages_path = CLAUDE / "settings.json"
    reglages = {}
    if reglages_path.exists():
        texte = reglages_path.read_text(encoding="utf-8").strip()
        reglages = json.loads(texte) if texte else {}
    stop = reglages.setdefault("hooks", {}).setdefault("Stop", [])
    if any("dire-correction.py" in h.get("command", "")
           for groupe in stop for h in groupe.get("hooks", [])):
        print("3. Hook de la voix : déjà présent dans", reglages_path)
    else:
        if reglages_path.exists():
            shutil.copy(reglages_path, str(reglages_path) + ".avant-anglais")
        stop.append({"hooks": [{"type": "command", "command": commande_hook(),
                                "timeout": 10}]})
        reglages_path.write_text(json.dumps(reglages, indent=2, ensure_ascii=False) + "\n",
                                 encoding="utf-8")
        print("3. Hook de la voix : ajouté à", reglages_path)

    py = "py" if os.name == "nt" else "python3"
    print()
    print("Terminé. Redémarre Claude Code, puis écris une phrase en anglais pour tester.")
    print('Test de la voix : %s parler.py "Hello, it works."' % py)


if __name__ == "__main__":
    main()
