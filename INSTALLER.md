# Installation guidée (procédure suivie par Claude)

Ce fichier est lu par Claude Code quand quelqu'un colle le prompt d'installation du
README. La personne n'est peut-être pas technique : Claude fait le travail, explique
chaque étape en une ou deux phrases simples, en français, sans jargon, et attend son
accord avant tout ce qui installe ou modifie quelque chose sur son ordinateur.

## Règles pour Claude

- Une étape à la fois. Avant chaque étape : dire ce qui va se passer et pourquoi,
  puis demander « On y va ? ». Après : dire si ça a marché.
- Ne jamais taper de mot de passe à la place de la personne. Quand un mot de passe,
  une licence ou une fenêtre d'autorisation du système apparaît, dire exactement
  quoi faire et attendre qu'elle confirme.
- Ne rien supprimer. Si un dossier, un fichier ou un réglage existe déjà, le garder.
- Si une étape échoue : expliquer simplement le problème, proposer une solution, ne
  pas enchaîner sur la suite comme si de rien n'était.
- Ne télécharger que depuis les sites officiels : github.com (ce dépôt), docker.com,
  python.org, git-scm.com, ou le gestionnaire de paquets du système.
- Garder la fin courte : ce qui marche, et les deux ou trois choses à retenir.

## Étapes

### 1. Connaître l'ordinateur
Détecter le système (macOS, Windows ou Linux) et dire lequel c'est. Vérifier ce qui
est déjà installé : `git`, Python 3 (`python3` ou `py` sous Windows), Docker
(`docker compose version`). Faire un petit résumé : « déjà là » / « à installer ».

### 2. Installer ce qui manque
Pour chaque outil manquant, proposer la méthode la plus simple pour ce système et
demander l'accord :
- **Git** : macOS, `xcode-select --install` (une fenêtre s'ouvre, cliquer
  Installer) ; Windows, Git for Windows depuis git-scm.com ; Linux, le paquet `git`.
- **Python 3** : macOS, déjà installé avec l'étape Git ; Windows, python.org (cocher
  « Add python.exe to PATH ») ; Linux, le paquet `python3`.
- **Docker** : macOS et Windows, Docker Desktop depuis docker.com (sur macOS, ou
  `brew install --cask docker` si Homebrew est là). La personne doit ouvrir Docker
  Desktop une première fois et accepter la licence elle-même. Sous Windows, Docker
  active WSL 2 et peut demander un redémarrage. Linux : Docker Engine et le plugin
  compose, selon la page de la distribution sur docs.docker.com, puis ajouter la
  personne au groupe `docker` (elle devra fermer et rouvrir sa session).
- Demander si le disque principal est presque plein. Si oui, expliquer comment
  mettre les données Docker sur un autre disque (Docker Desktop : Settings,
  Resources, Advanced, Disk image location).
Revérifier chaque outil après son installation.

### 3. Récupérer le programme
Proposer le dossier personnel (`~/english-practice-claude-code`) et prévenir qu'il
ne faudra plus le déplacer ensuite. S'il n'est pas déjà là :
`git clone https://github.com/thajavola/english-practice-claude-code.git ~/english-practice-claude-code`

### 4. Installer la correction dans Claude Code
Expliquer : « Claude va corriger ton anglais au début de chaque réponse, et une voix
lira la correction. » Puis, dans le dossier du programme, lancer `python3 install.py`
(`py install.py` sous Windows) et résumer ce qu'il a fait. Le script ne supprime
rien et garde une copie des réglages.

### 5. Choisir une bonne voix
Tester : `python3 parler.py "Hello, it works."` (`py` sous Windows). Demander si la
voix est agréable. Si elle est robotique, expliquer où installer une meilleure voix :
- macOS : Réglages Système, Accessibilité, Contenu énoncé, Voix du système, Gérer
  les voix ; en Anglais, télécharger « Ava (Améliorée) » ;
- Windows : Paramètres, Heure et langue, Voix ; ajouter Anglais (États-Unis) ;
- Linux : le paquet `espeak-ng`.

### 6. Lancer l'application web
Vérifier que Docker tourne (sur macOS et Windows, Docker Desktop doit être ouvert).
Dans le dossier du programme : `docker compose up -d --build`. La première fois,
cela prend quelques minutes. Puis ouvrir http://localhost:8080 et dire ce qu'on y
trouve : « Mon évolution » et « Leçon du soir ». Préciser qu'on n'y pratique pas :
la pratique se fait toujours dans Claude Code.

### 7. La dictée (facultatif)
Demander si la personne veut dicter au lieu d'écrire. Si oui, expliquer comment
l'activer en anglais sur son système (voir « Mettre en place la dictée » du README).

### 8. Tester et conclure
Dire à la personne de **fermer et rouvrir Claude Code** (pour qu'il lise la
correction), puis d'écrire une phrase en anglais, par exemple « I want deploy the
new version ». Elle doit voir la correction, entendre les voix, et la phrase doit
apparaître dans `erreurs.md`.

Terminer par trois rappels :
- pendant la journée, écrire ou dicter en anglais dans Claude Code, comme on peut :
  c'est là qu'on pratique (un message en français reçoit sa version anglaise) ;
- le soir, ouvrir Claude Code dans le dossier du programme et dire « Evening lesson » ;
- l'application est sur http://localhost:8080 (Docker doit être lancé) ;
- pour les mises à jour, coller le message de « Mettre à jour » du README.

## Mise à jour

Quand la personne colle le message « Mettre à jour » du README. Mêmes règles que plus
haut : expliquer simplement, ne rien installer sans son accord.

1. Aller dans le dossier du programme (par défaut `~/english-practice-claude-code`).
   S'il n'existe pas, le dire et proposer l'installation guidée.
2. `git fetch origin`, puis `git log --oneline HEAD..origin/main`.
   - Rien de nouveau : dire « Ton programme est à jour. » et s'arrêter.
   - Sinon : résumer en 3 à 6 phrases simples ce qui change pour elle (pas les noms
     de fichiers), puis demander : « Tu veux installer cette mise à jour ? ».
3. Si elle dit non : ne rien changer, et lui dire qu'elle pourra le faire plus tard.
4. Si elle dit oui :
   - `git status --short` : ses fichiers personnels (erreurs.md, donnees.js,
     historique.csv) ne sont pas suivis par Git et ne bougent pas. Si un autre fichier
     a été modifié par elle, le dire, en garder une copie (`git stash`), et prévenir
     qu'on pourra le remettre ;
   - `git pull --ff-only origin main` ;
   - la règle de correction : comparer `config/regle-claude.md` avec la règle
     installée dans `~/.claude/CLAUDE.md` (la partie qui commence par « # Correction de
     mon anglais dicté »). Si elles diffèrent, montrer en deux phrases ce qui change et
     demander l'accord ; si oui, faire une copie `~/.claude/CLAUDE.md.avant-mise-a-jour`,
     puis remplacer seulement cette partie en GARDANT sa ligne « Mon niveau actuel : »
     et tout ce qu'elle a ajouté elle-même ailleurs dans le fichier ;
   - `SOIR.md` : si elle l'a modifié (thème, etc.), garder ses changements ;
   - si Docker est installé et lancé : `docker compose up -d --build` (ses données
     restent dans le volume) ;
   - le hook de la voix se met à jour tout seul (il est dans le dossier du programme).
5. Dire ce qui a été installé, puis lui demander de **fermer et rouvrir Claude Code**.
