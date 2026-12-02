"""Lecture de erreurs.md, historique.csv et donnees.js, puis import dans PostgreSQL.

Les fichiers restent la référence (Claude Code les écrit) : chaque import
remplace erreurs, historique et donnees. La table pratique (ce que tu dis au
micro dans la page) n'existe que dans la base et n'est jamais effacée.
"""
import csv, io, json, os, re

SCHEMA = """
CREATE TABLE IF NOT EXISTS erreurs (
  id serial PRIMARY KEY, date date, ecrit text, corrige text, erreur text, revu text
);
CREATE TABLE IF NOT EXISTS historique (
  date date PRIMARY KEY, niveau text, niveau_suivant text,
  objectifs_ok int, objectifs_total int, erreurs int, phrases_non_construites int,
  regles_reussies int, regles_travaillees int, diagnostic text
);
CREATE TABLE IF NOT EXISTS donnees (
  id int PRIMARY KEY DEFAULT 1, contenu jsonb NOT NULL, maj timestamptz DEFAULT now()
);
CREATE TABLE IF NOT EXISTS pratique (
  id serial PRIMARY KEY, quand timestamptz DEFAULT now(), date_lecon date,
  point text, type text, fr text, attendu text, dit text, ok boolean
);
"""

DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def lire_erreurs(texte):
    """Lignes du tableau Markdown : | Date | Tu as écrit | Corrigé | Erreur | Revu |"""
    lignes = []
    for l in texte.splitlines():
        if not l.startswith("|"):
            continue
        cases = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cases) < 4 or not DATE.search(cases[0]):
            continue  # en-tête ou séparateur
        cases += [""] * (5 - len(cases))
        lignes.append({
            "date": DATE.search(cases[0]).group(0),
            "ecrit": cases[1], "corrige": cases[2], "erreur": cases[3],
            "revu": cases[4] if len(cases) == 5 else " | ".join(cases[4:]),
        })
    return lignes


def lire_historique(texte):
    ent = lambda v: int(v) if str(v).strip().lstrip("-").isdigit() else None
    out = []
    for r in csv.DictReader(io.StringIO(texte)):
        if not r.get("date"):
            continue
        out.append({
            "date": r["date"], "niveau": r.get("niveau"), "niveau_suivant": r.get("niveau_suivant"),
            "objectifs_ok": ent(r.get("objectifs_ok")), "objectifs_total": ent(r.get("objectifs_total")),
            "erreurs": ent(r.get("erreurs")),
            "phrases_non_construites": ent(r.get("phrases_non_construites")),
            "regles_reussies": ent(r.get("regles_reussies")),
            "regles_travaillees": ent(r.get("regles_travaillees")),
            "diagnostic": r.get("diagnostic"),
        })
    return out


def lire_donnees(texte):
    """window.DONNEES = {...};  ->  dict"""
    debut, fin = texte.index("{"), texte.rindex("}")
    return json.loads(texte[debut:fin + 1])


def lire(dossier, nom):
    chemin = os.path.join(dossier, nom)
    if not os.path.exists(chemin):
        return None
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def importer(conn, dossier):
    """Un fichier absent ou vide ne vide JAMAIS la table correspondante."""
    brut_e, brut_h, brut_d = (lire(dossier, n) for n in ("erreurs.md", "historique.csv", "donnees.js"))
    erreurs = lire_erreurs(brut_e) if brut_e else []
    historique = lire_historique(brut_h) if brut_h else []
    donnees = lire_donnees(brut_d) if brut_d else None
    fait = {}
    with conn.transaction(), conn.cursor() as cur:
        cur.execute(SCHEMA)
        if erreurs:
            cur.execute("TRUNCATE erreurs RESTART IDENTITY")
            cur.executemany(
                "INSERT INTO erreurs (date, ecrit, corrige, erreur, revu) "
                "VALUES (%(date)s, %(ecrit)s, %(corrige)s, %(erreur)s, %(revu)s)", erreurs)
            fait["erreurs"] = len(erreurs)
        if historique:
            cur.execute("TRUNCATE historique")
            cur.executemany(
                "INSERT INTO historique VALUES (%(date)s, %(niveau)s, %(niveau_suivant)s, "
                "%(objectifs_ok)s, %(objectifs_total)s, %(erreurs)s, %(phrases_non_construites)s, "
                "%(regles_reussies)s, %(regles_travaillees)s, %(diagnostic)s)", historique)
            fait["historique"] = len(historique)
        if donnees:
            cur.execute(
                "INSERT INTO donnees (id, contenu, maj) VALUES (1, %s, now()) "
                "ON CONFLICT (id) DO UPDATE SET contenu = EXCLUDED.contenu, maj = now()",
                (json.dumps(donnees),))
            fait["donnees"] = True
    return fait
