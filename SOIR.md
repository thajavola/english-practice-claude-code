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

**La pratique se fait dans Claude Code** (ou dans le chat avec Claude), jamais dans la page web :
la page montre seulement la leçon et l'évolution.

**Phrase pas construite = erreur.** Quand l'utilisateur n'arrive pas à construire une phrase et
demande « comment je dis… », la phrase (dans sa langue) et sa traduction sont notées dans
`erreurs.md` comme une erreur, et travaillées dans la leçon du soir.

## Langue selon le niveau
Le niveau du dernier diagnostic (`niveau.actuel`) fixe la langue de la leçon et de la pratique :
- **A1** : tout en français (explications, consignes) ; les phrases à dire sont données en français.
- **A2** : consignes en anglais simple (« Say it in English. », « Try again. », « Next sentence. ») ;
  les explications des erreurs restent en français ; les phrases à dire restent en français.
- **B1 et au-dessus** : tout en anglais, le français n'est plus accepté. Explications en anglais
  simple ; les phrases à dire sont données sous forme de situation ou de question en anglais
  (champ `fr` de la phrase = la consigne en anglais) ; une réponse en français est refusée
  (« Please say it in English. ») et compte comme une phrase ratée.

## Étapes
1. Lire `erreurs.md` : les lignes dont la colonne Revu est vide. Les lignes « (leçon) » sont les
   phrases ratées pendant la pratique de la veille au soir : elles comptent pour la leçon du jour
   (et dans le nombre d'erreurs du jour), en priorité.
1b. Les lignes « (à dire en anglais) » sont des messages écrits en français dans la journée, que
   Claude a choisis pour la leçon (version anglaise dans « Corrigé », règle à travailler dans
   « Erreur »). Ce ne sont pas des erreurs : elles ne comptent PAS dans le nombre d'erreurs du jour
   (étape 5), mais chacune devient une phrase à dire à la séance du soir (étape a).
2. Lire `donnees.js`.
3. Rattacher chaque erreur à un point existant (`points[].id`), sinon créer un point :
   `{"id": court, "titre": simple en français, "regle": 1 ou 2 phrases simples,
   "exemples": [{"faux", "juste"}] tirés des phrases de l'utilisateur, "vu": [], "lecons": []}`.
   Un mot faux à l'écrit (bird pour bug, now pour no…) va dans le point « orthographe »
   (id `orthographe`, titre « Le mot juste à l'écrit et à l'oral ») ET dans le vocabulaire
   avec sa prononciation. Une phrase pas construite va dans le point de la règle qui manquait.
4. Ajouter la date du jour (AAAA-MM-JJ) dans `vu` de chaque point touché aujourd'hui (une seule fois).
5. Dans `jours`, ajouter ou mettre à jour `{"date": aujourd'hui, "erreurs": nombre de lignes du jour, sans les « (à dire en anglais) »}`.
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
   - Puis compléter `phrases` jusqu'au MINIMUM de la séance du soir (au moins 20 phrases + 2
     questions de production, voir « Séance de pratique du soir »), même s'il y a peu ou pas
     d'erreurs aujourd'hui : on part alors du `programme` d'hier, des points « à refaire » et des
     critères du niveau suivant.
7. Réécrire `donnees.js` en gardant tout l'historique.
8. Remplir la colonne Revu des lignes traitées avec la date du jour.
9. Ouvrir l'application http://localhost:8080 (ou `soir.html` sans Docker : `open soir.html` sur
   macOS, `start soir.html` sous Windows, `xdg-open soir.html` sous Linux).
10. Dire en 2 ou 3 phrases : erreurs aujourd'hui (et la différence avec hier), points de la
    séance, et « Dis Ready pour la séance de pratique ».

## Séance de pratique du soir (TOUS LES SOIRS, même avec peu d'erreurs)

La séance a une taille MINIMUM, pour faire monter le niveau et l'évaluer chaque soir :
**au moins 20 phrases + 2 questions de production**. Elle est préparée à l'étape 6 (les `phrases`
de la leçon du jour) et complétée dans cet ordre jusqu'à 20 phrases :
  a. les paires du jour (phrase de sa journée, puis phrase test nouvelle), puis les lignes
     « (à dire en anglais) » du jour : la phrase en français, à dire en anglais ;
  b. les points « à refaire » (une paire chacun, phrases NOUVELLES) ;
  c. les priorités du `programme` d'hier (étape 14) ;
  d. les critères NON atteints du niveau CECR suivant (phrases nouvelles qui les travaillent) ;
  e. une révision des points « appris » il y a 3 jours ou plus (une phrase test chacun).
Chaque phrase ajoutée a `"type": "test"` (ou `"revision"` pour e) et son `point`. Toujours dans
le thème. Les 2 questions de production (`"type": "production"`, `"fr"` = la question en
français, `"en"` = la question en anglais) demandent de répondre en 2 ou 3 phrases, au niveau du
critère visé (ex. A2 : « Parle de ton équipe » / « Tell me about your team. »).
Pour changer le minimum, modifier « 20 phrases » ici.

11. Pratique orale : quand l'utilisateur dit « Ready », donner les phrases en français une par une.
    Il les dit en anglais ; corriger brièvement en français (en nommant la règle), faire dire
    la bonne phrase avec `python3 parler.py "…"` (sous Windows : `py parler.py "…"`), puis passer
    à la suivante. Si une phrase test est ratée : la règle n'est pas comprise, donner UNE autre
    phrase nouvelle sur la même règle avant de continuer. Pour une question de production :
    écouter la réponse, corriger les 2 erreurs les plus utiles, donner une meilleure version,
    noter ce qu'il sait faire (phrases complètes, passé, liens « because, so, then »…).
    À la fin : « X sur Y justes », dont les phrases tests.
12. Enregistrer la séance (elle est la base de l'évaluation) :
    - dans la leçon du jour, `"seance": {"date", "total", "justes", "par_point": {id: {"ok": n,
      "rate": n}}, "production": [{"question", "reponse", "corrige", "analyse"}]}` ;
    - pour chaque point, `"pratique": {"AAAA-MM-JJ": "ok" | "rate"}` (« rate » si au moins une
      phrase test ratée) ;
    - dans la leçon du jour, `"pratique": {"date", "erreurs": [{"faux", "juste"}]}` (la page les
      affiche) ;
    - chaque phrase ratée devient une ligne « (leçon) » dans erreurs.md, pour la séance de demain.
13. Diagnostic du niveau CECR (une ANALYSE de la journée, pas un malus). Analyser toutes les
   phrases du jour (corrections, phrases pas construites) ET la séance de pratique du soir
   (étape 12 : réussite par règle, réponses de production) sur deux axes :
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
13b. Langue du lendemain : écrire le niveau du jour (`actuel`) dans la ligne « Mon niveau actuel : »
   de `~/.claude/CLAUDE.md` (section « Langue selon mon niveau »), sans rien changer d'autre. Si le
   niveau change de palier (A1, A2, B1 et plus), le dire clairement à l'utilisateur.
14. Re-planification pédagogique (chaque soir ; cela consomme un peu plus de tokens). Relire
    l'historique (`niveaux`, `points`, les `seance` passées) et décider du programme de demain.
    Écrire dans `donnees.js` : `"programme": {"date", "bilan": 2 ou 3 phrases (ce qui progresse,
    ce qui bloque, sur plusieurs jours), "priorites": [3 à 5 ids de points à travailler demain],
    "critere_vise": le critère CECR à faire progresser en premier, "conseil": une phrase
    concrète pour la journée}`. Garder les programmes passés dans `programmes` (liste). Dire le
    bilan et le conseil à l'utilisateur. L'application affiche le programme sur l'accueil.

## Comment la page calcule le statut d'un point
- Nouveau : pas encore de leçon.
- En cours : leçon faite aujourd'hui.
- Réussi ce soir : leçon faite aujourd'hui et pratique « ok ».
- À refaire : l'erreur est revenue APRÈS la dernière leçon (date dans `vu` > dernière date de
  `lecons`), ou la pratique de la dernière leçon est « rate ».
- Appris : leçon faite un jour précédent, pratique réussie et pas revue depuis.
