#!/usr/bin/env python3
"""Hook Stop de Claude Code : le professeur d'anglais au quotidien.

Dans la derniere reponse de Claude, il cherche :
  - la ligne 🗣 : explication en francais, dite par une voix francaise ;
  - la ligne 🔊 : la phrase anglaise correcte, dite par une voix anglaise ;
  - les lignes « Tu as ecrit / Corrige / Erreurs », notees dans erreurs.md ;
  - pour un message ecrit en francais : « Tu as ecrit / En anglais / 📝 Pour le soir »,
    notees dans erreurs.md seulement si la ligne 📝 est la.
Les voix passent par parler.py (macOS, Windows ou Linux). Tout part en
arriere-plan pour ne pas bloquer Claude Code.

Le dossier du programme est celui qui contient ce fichier (hooks/..).
On peut le changer avec la variable d'environnement ANGLAIS_DOSSIER.
"""
import datetime, json, os, re, subprocess, sys

DOSSIER = os.environ.get("ANGLAIS_DOSSIER") or os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))
PARLER = os.path.join(DOSSIER, "parler.py")
ERREURS = os.path.join(DOSSIER, "erreurs.md")


def textes_du_dernier_tour(chemin):
    textes = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            try:
                e = json.loads(ligne)
            except ValueError:
                continue
            contenu = (e.get("message") or {}).get("content")
            if e.get("type") == "user":
                if isinstance(contenu, str) or (
                    isinstance(contenu, list)
                    and any(isinstance(b, dict) and b.get("type") == "text" for b in contenu)
                ):
                    textes = []
            elif e.get("type") == "assistant" and isinstance(contenu, list):
                textes += [b.get("text", "") for b in contenu
                           if isinstance(b, dict) and b.get("type") == "text"]
    return "\n".join(textes)


def nettoyer(s):
    return re.sub(r"[*_`]", "", s).strip().strip('"').strip()


def chercher(texte, motifs):
    for l in texte.splitlines():
        l = re.sub(r"^\s*>\s?", "", l)
        for m in motifs:
            r = re.match(r"^\s*(?:\*\*)?" + m + r"(?:\*\*)?\s*:?\s*(?:\*\*)?\s*(.+)$", l, re.I)
            if r:
                return nettoyer(r.group(1))
    return None


def noter_erreur(ecrit, corrige, erreur):
    if not (ecrit and corrige and os.path.exists(ERREURS)):
        return
    if nettoyer(ecrit).lower() == nettoyer(corrige).lower():
        return
    cell = lambda s: (s or "").replace("|", "/").replace("\n", " ")[:300]
    date = datetime.date.today().isoformat()
    with open(ERREURS, "a", encoding="utf-8") as f:
        f.write(f"| {date} | {cell(ecrit)} | {cell(corrige)} | {cell(erreur)} |  |\n")


def est_francais(t):
    """Vrai si l'explication est en français (accents ou mots courants)."""
    t = " " + t.lower() + " "
    if re.search(r"[éèêàçùôîœ]", t):
        return True
    mots = (" le ", " la ", " les ", " des ", " une ", " est ", " pas ", " pour ", " avec ", " dans ", " on ")
    return sum(m in t for m in mots) >= 2


def main():
    try:
        entree = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    except ValueError:
        return
    if entree.get("stop_hook_active"):
        return
    chemin = entree.get("transcript_path")
    if not chemin or not os.path.exists(chemin):
        return
    texte = textes_du_dernier_tour(chemin)
    if "🔊" not in texte:
        return

    ecrit = chercher(texte, ["Tu as [ée]crit", "You wrote"])
    corrige = chercher(texte, ["Corrig[ée]", "Correct(?:ed)?"])
    if corrige:
        noter_erreur(ecrit, corrige, chercher(texte, ["Erreurs?", "Mistakes?"]))
    else:
        # Message écrit dans sa langue : la version anglaise n'est notée que si
        # Claude l'a choisie pour le soir (ligne 📝).
        pour_le_soir = chercher(texte, ["📝 ?Pour le soir"])
        en_anglais = chercher(texte, ["En anglais"])
        if pour_le_soir and en_anglais:
            noter_erreur("(à dire en anglais) " + (ecrit or ""), en_anglais, pour_le_soir)

    fr = chercher(texte, ["🗣️?"])
    en = chercher(texte, ["🔊"])
    # Au niveau B1 et plus, la ligne 🗣 est en anglais : la voix anglaise la lit.
    voix = "--fr" if (fr and est_francais(fr)) else "--en"
    args = ([voix, fr] if fr else []) + (["--en", en] if en else [])
    if not args or not os.path.exists(PARLER):
        return
    # Les deux voix l'une apres l'autre, dans un processus detache.
    options = {}
    if os.name == "nt":
        options["creationflags"] = 0x00000008 | 0x08000000  # DETACHED_PROCESS, CREATE_NO_WINDOW
    else:
        options["start_new_session"] = True
    subprocess.Popen([sys.executable, PARLER] + args, stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **options)

if __name__ == "__main__":
    main()
