"""Page web « Mon anglais » sur http://localhost:8080

  /            historique des erreurs, évolution, pratique au micro
  /lecon       ta page soir.html, avec les données lues dans la base
  /api/...     les données en JSON (lecture), et POST /api/pratique

Si erreurs.md, historique.csv ou donnees.js ont changé depuis le dernier import,
ils sont réimportés automatiquement à la prochaine requête.
"""
import datetime, json, os, threading, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

import psycopg
from psycopg.rows import dict_row

import importer

DB = os.environ["DATABASE_URL"]
DOSSIER = os.environ.get("DOSSIER", "/data")
STATIC = os.path.join(os.path.dirname(__file__), "static")
FICHIERS = ["erreurs.md", "historique.csv", "donnees.js"]
_verrou = threading.Lock()
_derniere_signature = None


def signature():
    sig = []
    for f in FICHIERS:
        try:
            s = os.stat(os.path.join(DOSSIER, f))
            sig.append((s.st_mtime_ns, s.st_size))
        except FileNotFoundError:
            sig.append(None)
    return tuple(sig)


def importer_si_change(force=False):
    global _derniere_signature
    with _verrou:
        sig = signature()
        if not force and sig == _derniere_signature:
            return None
        with psycopg.connect(DB) as conn:
            res = importer.importer(conn, DOSSIER)
        _derniere_signature = sig
        print("import", datetime.datetime.now().isoformat(timespec="seconds"), res)
        return res


def requete(sql, params=()):
    with psycopg.connect(DB, row_factory=dict_row) as conn:
        return conn.execute(sql, params).fetchall()


def en_json(o):
    if isinstance(o, (datetime.date, datetime.datetime)):
        return o.isoformat()
    raise TypeError(type(o))


class Page(BaseHTTPRequestHandler):
    def envoyer(self, corps, type_="application/json; charset=utf-8", code=200):
        if isinstance(corps, (dict, list)):
            corps = json.dumps(corps, default=en_json, ensure_ascii=False)
        if isinstance(corps, str):
            corps = corps.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", type_)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corps)

    def fichier(self, chemin, type_):
        with open(chemin, "rb") as f:
            self.envoyer(f.read(), type_)

    def donnees(self):
        r = requete("SELECT contenu FROM donnees WHERE id = 1")
        return r[0]["contenu"] if r else {}

    def do_GET(self):
        try:
            importer_si_change()
            p = self.path.split("?")[0]
            if p == "/":
                self.fichier(os.path.join(STATIC, "index.html"), "text/html; charset=utf-8")
            elif p == "/lecon":
                self.fichier(os.path.join(DOSSIER, "soir.html"), "text/html; charset=utf-8")
            elif p == "/donnees.js":
                self.envoyer("window.DONNEES = " + json.dumps(self.donnees(), ensure_ascii=False) + ";",
                             "application/javascript; charset=utf-8")
            elif p == "/api/erreurs":
                self.envoyer(requete("SELECT * FROM erreurs ORDER BY date DESC, id DESC"))
            elif p == "/api/historique":
                self.envoyer(requete("SELECT * FROM historique ORDER BY date"))
            elif p == "/api/pratique":
                self.envoyer(requete("SELECT * FROM pratique ORDER BY quand DESC LIMIT 200"))
            elif p == "/api/jours":
                self.envoyer(self.donnees().get("jours") or [])
            elif p == "/api/lecon":
                lecons = self.donnees().get("lecons") or []
                self.envoyer(lecons[-1] if lecons else {})
            else:
                self.envoyer({"erreur": "introuvable"}, code=404)
        except Exception as e:  # la page affiche le message au lieu de planter
            self.envoyer({"erreur": str(e)}, code=500)

    def do_POST(self):
        try:
            p = self.path.split("?")[0]
            if p == "/api/import":
                self.envoyer(importer_si_change(force=True))
            elif p == "/api/pratique":
                n = int(self.headers.get("Content-Length") or 0)
                d = json.loads(self.rfile.read(n) or b"{}")
                champs = ["date_lecon", "point", "type", "fr", "attendu", "dit", "ok"]
                with psycopg.connect(DB) as conn:
                    conn.execute(
                        "INSERT INTO pratique (date_lecon, point, type, fr, attendu, dit, ok) "
                        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                        [d.get(c) for c in champs])
                self.envoyer({"ok": True})
            else:
                self.envoyer({"erreur": "introuvable"}, code=404)
        except Exception as e:
            self.envoyer({"erreur": str(e)}, code=500)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    for essai in range(30):  # la base peut mettre quelques secondes à démarrer
        try:
            importer_si_change(force=True)
            break
        except psycopg.OperationalError:
            time.sleep(1)
    print("Mon anglais : http://localhost:8080")
    ThreadingHTTPServer(("0.0.0.0", 8080), Page).serve_forever()
