# Leçon du soir (« Evening lesson »)

L'utilisateur lance la leçon lui-même, à la voix, en disant « Evening lesson » (ou « leçon du
soir ») dans une session Claude Code ouverte dans ce dossier. Jamais d'envoi automatique.
Répondre en français, court, au niveau de l'utilisateur. Pas de professeur humain à suggérer.

**Thème : l'anglais technique au travail (informatique).** Les phrases tests,
le vocabulaire et les exemples restent dans ce thème : parler de son travail, de son équipe,
des serveurs, du déploiement, des bugs, de la sauvegarde, de l'infrastructure. Pas de phrases
de la vie courante. (Pour un autre thème, modifier ce paragraphe et `objectif` dans `donnees.js`.)

## Fichiers
- `erreurs.md` : carnet rempli automatiquement par le hook de correction (une ligne par correction).
  Colonne Revu vide = erreur pas encore travaillée. Des lignes peuvent aussi être ajoutées à la
  main ou par Claude, marquées « (chat) » : elles comptent comme les autres.
  Compter TOUTES les lignes du jour. Pas d'excuse « dictée » : ce qui est écrit est analysé.
  La dictée écrit toujours des mots qui existent ; un mot faux à l'écrit (mal orthographié, ou
  un mot qui existe mais n'est pas le bon : bird pour bug) est une faute d'orthographe ou de
  prononciation, à corriger et à compter comme les autres.
- `donnees.js` : tout le suivi (jours, points de grammaire, leçons). `window.DONNEES = {...}` en JSON valide.
  S'il n'existe pas, le créer à partir de `donnees.example.js`.
- `soir.html` : la page (évolution + leçon). Ne pas la modifier : elle se remplit avec `donnees.js`.

**Niveau CECR (A1, A2, B1, B2, C1, C2).** La leçon s'adapte au niveau du jour. `donnees.js`
contient `niveau` (le niveau actuel, le suivant, et les `criteres` à atteindre pour passer au
suivant) et l'historique `niveaux`. Le niveau est un DIAGNOSTIC fait chaque soir par l'analyse
de la journée (voir l'étape 9), jamais un système de points ou de malus. Il peut monter ou
redescendre. Les leçons visent d'abord les critères pas encore atteints du niveau suivant.

**Phrase pas construite = erreur.** Quand l'utilisateur n'arrive pas à construire une phrase et
demande « comment je dis… », la phrase (dans sa langue) et sa traduction sont notées dans
`erreurs.md` comme une erreur, et travaillées dans la leçon du soir.

## Étapes
1. Lire `erreurs.md` : les lignes dont la colonne Revu est vide. Les lignes « (leçon) » sont les
   phrases ratées pendant la pratique de la veille au soir : elles comptent pour la leçon du jour
   (et dans le nombre d'erreurs du jour), en priorité.
1b. Si l'interface web Docker tourne (`curl -s http://localhost:8080/api/pratique`), lire les
   phrases dites au micro dans la page depuis la dernière leçon : celles avec `"ok": false`
   comptent comme des erreurs « (leçon) » du jour, à ajouter dans `erreurs.md`.
2. Lire `donnees.js`.
3. Rattacher chaque erreur à un point existant (`points[].id`), sinon créer un point :
   `{"id": court, "titre": simple en français, "regle": 1 ou 2 phrases simples,
   "exemples": [{"faux", "juste"}] tirés des phrases de l'utilisateur, "vu": [], "lecons": []}`.
   Un mot faux à l'écrit (bird pour bug, now pour no…) va dans le point « orthographe »
   (id `orthographe`, titre « Le mot juste à l'écrit et à l'oral ») ET dans le vocabulaire
   avec sa prononciation. Une phrase pas construite va dans le point de la règle qui manquait.
4. Ajouter la date du jour (AAAA-MM-JJ) dans `vu` de chaque point touché aujourd'hui (une seule fois).
5. Dans `jours`, ajouter ou mettre à jour `{"date": aujourd'hui, "erreurs": nombre de lignes du jour}`.
6. Créer la leçon du jour dans `lecons` (une par date, remplacer si elle existe) :
   - `points` : TOUS les points vus aujourd'hui. Un point qui avait déjà eu sa leçon et qui revient
     = on refait la leçon : remplacer ses exemples par les nouvelles phrases ratées.
     Ajouter la date du jour dans `lecons` de chacun de ces points.
   - `vocabulaire` : 6 à 12 mots utiles dans le thème (en priorité les mots mal dictés
     ou corrigés du jour qui sont dans ce thème) : `{"en", "pron", "fr"}`,
     prononciation à la française avec la syllabe forte en MAJUSCULES (« ol-RÈ-di »).
   - `phrases` : pour CHAQUE point de la leçon, une paire (le but n'est pas d'apprendre par
     cœur, mais de vérifier que la règle est comprise) :
     `{"point": id, "type": "lecon", "fr", "en"}` = une phrase du jour de l'utilisateur, corrigée ;
     `{"point": id, "type": "test", "fr", "en"}` = une phrase NOUVELLE, jamais vue, qui utilise
     la même règle (courte, vocabulaire simple, dans le thème).
   - S'il n'y a aucune erreur aujourd'hui : pas de nouveaux points ; la leçon reprend les points
     « à refaire » ou ceux de la dernière leçon (révision).
7. Réécrire `donnees.js` en gardant tout l'historique.
8. Remplir la colonne Revu des lignes traitées avec la date du jour.
9. Diagnostic du niveau CECR (une ANALYSE de la journée, pas un malus). Analyser toutes les
   phrases du jour (corrections, phrases pas construites, pratique de la veille) sur deux axes :
   - les ERREURS du jour (quelles règles manquent, à l'écrit comme à l'oral) ;
   - la QUALITÉ de la discussion du jour : se fait-il comprendre, longueur et richesse des
     phrases, vocabulaire, sait-il expliquer, questionner, raconter, construire seul sans
     demander « comment on dit ».
   Comparer avec les descripteurs officiels du CECR. Écrire dans `niveau` :
   `{"date": jour analysé, "actuel": "A1", "nom": "Découverte", "suivant": "A2",
   "nom_suivant": "Survie", "criteres": [{"texte", "ok"}], "diagnostic": "…"}`.
   Noms des niveaux : A1 Découverte, A2 Survie, B1 Seuil, B2 Avancé, C1 Autonome, C2 Maîtrise.
   `criteres` : 6 à 10 objectifs concrets du niveau suivant, dans le thème ; `ok: true` si
   l'utilisateur le réussit globalement dans la journée. `actuel` peut monter ou redescendre.
   `diagnostic` : 2 ou 3 phrases simples (ce qu'il sait faire, ce qui manque, le niveau).
   Ajouter `{"date", "niveau", "criteres_ok", "criteres"}` dans `niveaux` (un par date).
10. Ouvrir `soir.html` dans le navigateur : `open soir.html` (macOS), `start soir.html`
   (Windows), `xdg-open soir.html` (Linux).
11. Dire en 2 ou 3 phrases : le niveau du jour et le suivant, erreurs aujourd'hui (et la
    différence avec hier), points appris, points à refaire.
12. Pratique orale : quand l'utilisateur dit « Ready », donner les phrases en français une par une,
    dans l'ordre des paires : la phrase de sa journée, puis la phrase nouvelle (test) de la même règle.
    Il les dit en anglais ; corriger brièvement en français (en nommant la règle), faire dire
    la bonne phrase avec `python3 parler.py "…"` (sous Windows : `py parler.py "…"`), puis passer à la suivante.
    Si la phrase test est ratée : la règle n'est pas comprise → donner UNE autre phrase nouvelle
    sur la même règle avant de continuer. À la fin : « X sur Y justes », dont les phrases tests.
    Une phrase test ratée compte comme une erreur du jour pour ce point (ajouter une ligne
    « (leçon) » dans erreurs.md), pour que la leçon soit refaite le lendemain.
13. Après la pratique, noter le résultat dans `donnees.js` :
    - dans chaque point pratiqué : `"pratique": {"AAAA-MM-JJ": "ok"}` ou `"rate"` ;
    - dans la leçon du jour : `"pratique": {"date": "AAAA-MM-JJ", "erreurs": [{"faux", "juste"}]}`
      avec les phrases ratées (la page les affiche sous « Pratique du … »).

## Comment la page calcule le statut d'un point
- Nouveau : pas encore de leçon.
- En cours : leçon faite aujourd'hui.
- Réussi ce soir : leçon faite aujourd'hui et pratique « ok ».
- À refaire : l'erreur est revenue APRÈS la dernière leçon (date dans `vu` > dernière date de
  `lecons`), ou la pratique de la dernière leçon est « rate ».
- Appris : leçon faite un jour précédent, pratique réussie et pas revue depuis.
