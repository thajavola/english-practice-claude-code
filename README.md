# Pratiquer l'anglais en travaillant avec Claude Code

Construit avec Claude Code. Licence MIT : garde la mention du projet d'origine dans ta copie ou ton fork.

Voici une autre manière de pratiquer ton anglais, adaptée à tous les niveaux :
tu écris (ou tu dictes) tes demandes à Claude **en anglais** pendant ton travail,
et tu progresses sur tes vraies phrases de tous les jours.

Le dépôt est ouvert : à toi d'ajuster les prompts à ton niveau, à ta langue et à
tes besoins (voir « Adapter le programme »).

## Installer en 3 étapes (même sans connaissances techniques)

Tu n'as pas besoin de savoir utiliser un terminal : **Claude installe tout pour toi**,
étape par étape, et te demande ton accord avant chaque étape.

1. **Prends un abonnement Claude Pro** (ou supérieur) et installe **Claude Code**,
   par exemple l'application de bureau Claude (onglet Code) : voir claude.com.
2. **Ouvre Claude Code** et colle ce message :

```text
Installe pour moi le programme « Pratiquer l'anglais en travaillant avec Claude Code ».
Récupère-le depuis https://github.com/thajavola/english-practice-claude-code dans mon
dossier personnel (dans un dossier english-practice-claude-code). Si Git manque, aide-moi
d'abord à l'installer. Ensuite, lis le fichier INSTALLER.md du programme et suis-le
étape par étape. Je ne suis pas technique : explique simplement chaque étape en français,
demande-moi mon accord avant d'installer ou de modifier quoi que ce soit, et dis-moi
exactement quoi faire quand il faut un mot de passe ou accepter une licence.
```

3. **Réponds à Claude** au fur et à mesure. À la fin, il te montre comment tester.

Compte 15 à 30 minutes, surtout pour télécharger Docker. Tu préfères tout faire
toi-même ? Suis « Installation à la main » plus bas.

## Mettre à jour

Le programme s'améliore de temps en temps. Pour savoir s'il y a du nouveau, ouvre
Claude Code et colle ce message : Claude regarde, te dit simplement ce qui a changé,
et **te demande si tu veux l'installer**. Sans ton accord, il ne change rien.

```text
Vérifie s'il y a une mise à jour du programme « Pratiquer l'anglais en travaillant
avec Claude Code » (dossier english-practice-claude-code dans mon dossier personnel).
Lis la partie « Mise à jour » du fichier INSTALLER.md et suis-la. Dis-moi en français
simple ce qui a changé, puis demande-moi si je veux l'installer ou pas. Ne touche
jamais à mes fichiers personnels (erreurs.md, donnees.js, historique.csv).
```

## Le principe

**Pendant la journée**

1. Tu écris ou tu dictes ta demande en anglais dans Claude Code, comme tu peux.
   **C'est dans Claude Code que tu pratiques**, toujours : c'est là que tu parles,
   que tu es corrigé et que tes phrases sont notées.
2. Claude commence sa réponse par une correction très courte, en français :
   ta phrase, la phrase corrigée, et une ou deux explications simples.
3. Une voix française dit l'explication, puis une voix anglaise dit la bonne
   phrase. Tu peux la répéter à voix haute.
4. Claude fait ensuite la tâche normalement, en français : la correction ne
   t'empêche pas de travailler.
5. Chaque correction est notée automatiquement dans un carnet, `erreurs.md`.
   Ce qui est écrit est analysé : un mot mal écrit compte comme une faute
   d'orthographe, même en dictée. Et si tu n'arrives pas à construire une phrase
   (« comment je dis… ? »), Claude te la donne et la note aussi : elle sera
   travaillée le soir.
6. Tu écris en français parce que tu es pressé ? Claude te donne d'abord la
   **version anglaise** de ton message (que la voix lit), puis fait la tâche. Il en
   choisit quelques-unes, les plus utiles pour ton programme du jour, et les note
   pour la séance du soir : tu les diras en anglais.

**Le soir**

7. Dans Claude Code, ouvert dans le dossier du programme, tu dis
   « **Evening lesson** » (ou « leçon du soir »).
8. Claude lit tes erreurs du jour, les regroupe en points de grammaire, et prépare
   une leçon : la règle, des exemples tirés de TES phrases, du vocabulaire avec la
   prononciation, et des phrases à dire. Le thème par défaut est l'anglais
   technique au travail, en informatique (modifiable dans `SOIR.md`).
9. Claude évalue ton **niveau CECR** du jour (A1, A2, B1, B2, C1, C2, l'échelle
   européenne des langues) et le niveau suivant à viser, avec ses objectifs. Ce
   n'est pas un compteur de points ni un malus : c'est une analyse de ta journée,
   tes erreurs ET la qualité de tes échanges (te faire comprendre, la longueur et
   la richesse de tes phrases, expliquer, questionner, construire seul). Le
   niveau peut monter ou redescendre, et les leçons visent les objectifs qui
   manquent pour le niveau suivant.
10. Tu retrouves tout dans l'application web (http://localhost:8080), qui a deux
   pages : **Mon évolution** (ton niveau, ton programme, tes erreurs par jour, tes
   règles) et **Leçon du soir** (règles, vocabulaire, avec des boutons pour écouter).
   On n'y pratique pas : la pratique se fait dans Claude Code. La page `soir.html`
   reste disponible sans Docker.
11. Tu dis « **Ready** » : une séance de pratique d'au moins **20 phrases et 2
    questions**, tous les soirs, même les jours où tu as peu écrit. Pour chaque règle,
    Claude te donne une phrase de ta journée en français, puis une phrase NOUVELLE qui
    utilise la même règle ; il ajoute les règles à refaire, une révision, et 2 questions
    où tu réponds en 2 ou 3 phrases. Tu les dis en anglais, Claude corrige. La phrase
    nouvelle vérifie que tu as compris la règle, pas que tu l'as apprise par cœur.
12. Si une erreur revient le lendemain, ou si tu rates la phrase test, la leçon
    sur ce point est refaite.
13. Le résultat de la séance sert à évaluer ton niveau, puis Claude refait ton
    **programme** pour le lendemain : bilan sur plusieurs jours, 3 à 5 priorités et un
    conseil pour ta journée, affichés dans « Mon évolution ».

**La langue suit ton niveau.** En A1, Claude t'explique tout en français. En A2, il te
répond et te donne les consignes en anglais simple, mais explique encore tes erreurs en
français. À partir de B1, tout se passe en anglais : un message en français n'est plus
accepté, Claude te demande de l'écrire en anglais et t'aide à commencer la phrase. Le
niveau est mis à jour chaque soir par la leçon.

Rien n'est automatique le soir : c'est toi qui lances la leçon.

## Prérequis

Le programme marche sur **macOS, Windows et Linux**.

- **Un abonnement Claude Pro** (ou supérieur), qui inclut Claude Code : 20 $ par
  mois, ou 17 $ par mois en annuel (200 $ payés d'avance), hors taxes. Voir
  « Combien ça coûte » plus bas.
- **Claude Code** installé et fonctionnel (terminal, application de bureau ou
  extension d'éditeur).
- **Python 3**, pour le hook, la voix et l'installation.
  - macOS : tape `python3 --version` ; s'il manque, macOS propose de l'installer.
  - Windows : installe Python depuis python.org (coche « Add python.exe to PATH »),
    puis vérifie avec `py --version`.
  - Linux : déjà présent presque partout (`python3 --version`).
- **Docker** (Docker Desktop sur macOS et Windows, Docker Engine sur Linux), pour
  l'application web : voir l'étape 2. Gratuit pour un usage personnel.
- **Git** pour récupérer le programme (sous Windows, Git for Windows, que Claude
  Code demande déjà).
- **Une voix** (facultatif mais conseillé) : voir l'étape 4. Sans voix, la
  correction écrite et le carnet marchent quand même.

## Combien ça coûte

Le programme est gratuit. Il faut seulement un abonnement Claude qui inclut
Claude Code, que tu utilises de toute façon pour ton travail.

Pour comparer, voici des prix habituels de l'apprentissage de l'anglais
(fourchettes indicatives, vérifiées le 1er décembre 2026) :

| Formule | Prix indicatif | Ce qu'elle apporte |
|---|---|---|
| **Ce programme + Claude Pro** | 20 $ par mois (17 $ en annuel), hors taxes | Correction de tes vraies phrases de travail, voix, leçon chaque soir sur tes erreurs, pratique orale |
| Applications (Babbel, Duolingo Max) | environ 8 à 16 € par mois | Leçons structurées, exercices, suivi de progression |
| Cours particuliers en ligne (Preply, italki) | environ 20 à 30 $ de l'heure, soit 80 à 120 $ par mois à 1 h par semaine | Un professeur humain, conversation réelle |
| Cours particuliers en France | environ 20 à 22 € de l'heure en moyenne | Un professeur humain, souvent à domicile |
| École de langues (par exemple British Council Paris) | environ 27 à 29 € de l'heure, soit 1 750 € pour 60 h par an | Cours en groupe, programme complet, certification |

Ces formules ne font pas la même chose et se complètent : un professeur ou une
école apportent une vraie conversation et un programme, ce programme apporte une
pratique quotidienne sur ce que tu écris vraiment au travail. Les prix changent
souvent : vérifie-les sur le site de chaque service.

Sources : [claude.com/pricing](https://claude.com/pricing),
[Babbel](https://parrainduweb.fr/blog/abonnement-babbel),
[Super Duolingo et Max](https://sur-le-bout-de-la-langue.com/super-duolingo-prix/),
[italki contre Preply](https://www.italki.com/en/blog/italki-vs-preply),
[Preply et italki](https://intonetic.com/preply-vs-italki/),
[Superprof](https://www.superprof.fr/blog/prix-cours-danglais-a-domicile/),
[British Council, brochure adultes 2026-2027](https://www.britishcouncil.fr/sites/default/files/brochure_adultes_cours_anglais_british_council_2026_2027_0.pdf).

## Installation à la main

Les mêmes étapes que l'installation guidée, si tu préfères les faire toi-même.

### 1. Récupérer le programme

Choisis un dossier où il restera (il ne faut plus le déplacer ensuite, le hook
pointe dessus). Par exemple dans ton dossier personnel :

```bash
git clone https://github.com/thajavola/english-practice-claude-code.git ~/english-practice-claude-code
```

```bash
cd ~/english-practice-claude-code
```

Sous Windows, ces deux commandes marchent aussi dans PowerShell ou Git Bash.

### 2. Installer Docker

**macOS**
1. Installe **Docker Desktop** depuis docker.com (ou `brew install --cask docker`),
   ouvre-le et accepte la licence (gratuite pour un usage personnel).
2. Facultatif, si ton disque principal est petit : Settings, Resources, Advanced,
   **Disk image location**, choisis un dossier sur un autre disque, puis Apply &
   restart. Si le disque est externe, autorise Docker dans Réglages Système,
   Confidentialité et sécurité, Fichiers et dossiers, **Volumes amovibles**.
3. Alternative sans fenêtre : **Colima** (`brew install colima docker docker-compose`,
   puis `colima start`).

**Windows 10 et 11**
1. Installe **Docker Desktop** depuis docker.com. Il active **WSL 2** (le sous-système
   Linux de Windows) : accepte, puis redémarre si on te le demande.
2. Facultatif : Settings, Resources, Advanced, **Disk image location** pour mettre
   les données sur un autre disque (par exemple `D:\Docker`).
3. Place le dossier du programme dans ton dossier personnel (`C:\Users\toi\...`) :
   Docker Desktop y a accès sans réglage.

**Linux**
1. Installe **Docker Engine** et le plugin **compose** en suivant la page de ta
   distribution sur docs.docker.com (Ubuntu, Debian, Fedora…). Sur Ubuntu ou Debian,
   le paquet `docker-compose-v2` existe aussi.
2. Ajoute-toi au groupe docker pour ne pas taper `sudo` à chaque fois :
   `sudo usermod -aG docker $USER`, puis ferme et rouvre ta session.
3. Facultatif : pour stocker les données ailleurs, ajoute
   `{"data-root": "/chemin/vers/docker"}` dans `/etc/docker/daemon.json`, puis
   `sudo systemctl restart docker`.

Vérifie partout avec :

```bash
docker compose version
```

### 3. Installer la correction dans Claude Code

macOS et Linux :

```bash
python3 install.py
```

Windows (PowerShell) :

```powershell
py install.py
```

Le script ne supprime rien. Il :

- crée ton carnet `erreurs.md` et ton fichier de suivi `donnees.js` à partir des
  modèles `erreurs.example.md` et `donnees.example.js` ;
- ajoute la règle de correction à la fin de `~/.claude/CLAUDE.md` (le fichier
  d'instructions que Claude Code lit dans toutes tes sessions) ;
- ajoute le hook de la voix dans `~/.claude/settings.json`, après en avoir fait
  une copie `settings.json.avant-anglais`.

`~` est ton dossier personnel : `/Users/toi` sur macOS, `/home/toi` sur Linux,
`C:\Users\toi` sur Windows. Relancer le script ne fait rien de plus : il voit que
tout est déjà en place.

### 3 bis. Installation à la main (si tu préfères)

1. Copie `erreurs.example.md` en `erreurs.md`, et `donnees.example.js` en `donnees.js`.
2. Ouvre `~/.claude/CLAUDE.md` (crée-le s'il n'existe pas) et colle à la fin le
   contenu de `config/regle-claude.md`.
3. Ouvre `~/.claude/settings.json` et ajoute le bloc `hooks` de
   `config/settings-hook.json`, en remplaçant `/CHEMIN/VERS/` par le vrai chemin du
   dossier. Sous Windows, écris le chemin avec des `/` (`C:/Users/toi/...`) et
   remplace `python3` par le chemin complet de `python.exe` entre guillemets. Si tu
   as déjà des hooks `Stop`, ajoute celui-ci dans la liste existante.

### 4. Installer une bonne voix

`parler.py` détecte ton système et choisit tout seul une voix anglaise et une
voix française. Les meilleures voix s'installent ainsi :

**macOS** : les voix par défaut sont robotiques. Va dans Réglages Système,
Accessibilité, Contenu énoncé (ou Contenu parlé), Voix du système, Gérer les voix.
Dans Anglais, télécharge **Ava (Améliorée)** ou une voix marquée Premium ; dans
Français, une voix Améliorée. La liste : `say -v '?'`.

**Windows** : Paramètres, Heure et langue, Voix (ou Langue et région). Ajoute la
voix **Anglais (États-Unis)** ou **Anglais (Royaume-Uni)** si elle manque, et une
voix française. Windows 10 et 11 ont en général déjà Zira ou David (anglais) et
Hortense (français).

**Linux** : installe `espeak-ng` (voix simple mais claire) :

```bash
sudo apt install espeak-ng
```

(ou `sudo dnf install espeak-ng`, `sudo pacman -S espeak-ng`). Le programme sait
aussi utiliser `spd-say` (speech-dispatcher) s'il est déjà là.

Pour imposer une voix, écris son nom exact dans un fichier `.voix` (anglais) ou
`.voix-fr` (français) du dossier, par exemple `Ava (Enhanced)` sur macOS,
`Microsoft Zira Desktop` sur Windows, `en-us` sur Linux.

Teste (sous Windows, remplace `python3` par `py`) :

```bash
python3 parler.py "Hello, it works."
```

```bash
python3 parler.py --fr "Bonjour, ça marche."
```

### 5. Lancer l'application web

Dans le dossier du programme (après l'étape 3, qui crée `erreurs.md` et `donnees.js`) :

```bash
docker compose up -d --build
```

Ouvre http://localhost:8080. La page n'est accessible que depuis ta machine.

Arrêter (tes données restent dans le volume) :

```bash
docker compose down
```

Relancer plus tard :

```bash
docker compose up -d
```

Tout effacer, base comprise (tes fichiers `erreurs.md` et `donnees.js` ne sont pas
touchés, et la base se remplit à nouveau au lancement suivant) :

```bash
docker compose down -v
```

### 6. Redémarrer Claude Code

Ferme et rouvre Claude Code pour qu'il lise la règle et le hook. Écris une phrase
en anglais, par exemple « I want deploy the new version ». Tu dois voir la
correction, entendre les deux voix, et une ligne doit apparaître dans `erreurs.md`.

## L'application web

L'étape 5 lance deux conteneurs sur ta machine :
une base **PostgreSQL** (tes données dans un volume Docker) et une application web
sur **http://localhost:8080**, avec deux pages (menu en bas de l'écran sur téléphone) :

- **Mon évolution** : ton niveau CECR et ses objectifs, ton programme du jour, tes
  erreurs par jour, tes règles de grammaire et ton historique ;
- **Leçon du soir** : les règles, le vocabulaire et le score de la séance, avec la voix.

**On pratique dans Claude Code, pas dans l'application** : c'est Claude qui t'écoute
(ou te lit), te corrige et note tes phrases. L'application sert à relire ta leçon et
à voir ta progression.

> **Recommandation, après plusieurs jours d'utilisation** : l'application Claude a déjà
> une dictée plus précise que celle d'une page web, et Claude comprend et corrige mieux
> ce que tu dis directement dans sa zone de saisie. Utilise donc la zone de saisie et
> la dictée de Claude, pour tes demandes comme pour tes séances de pratique.

Rien ne change côté Claude Code : il écrit toujours `erreurs.md` et `donnees.js`.
L'interface les lit **en lecture seule** et les réimporte dans la base dès qu'ils
changent. Elle ne peut ni les modifier ni les effacer, et un fichier absent ne vide
jamais la base. Elle n'appelle pas Claude : pas de clé API à payer en plus.

## Pratiquer aussi dans l'application Claude (chat)

La correction installée plus haut marche dans Claude Code. Pour l'avoir aussi dans
l'application Claude (les conversations du chat), ajoute le skill du dossier
`skill/english-practice-correction` :

1. Compresse le dossier `skill/english-practice-correction` en fichier .zip.
2. Dans Claude : Réglages, Capacités (ou Personnaliser), Skills, puis importe le .zip.
3. Ouvre une nouvelle conversation et écris une phrase en anglais, puis une en français.

Dans le chat, Claude corrige ton anglais, ou te donne la version anglaise de ton
message en français (après 🇬🇧), puis fait la tâche. Il n'y a pas de voix ni de carnet
automatique dans le chat : ça, c'est dans Claude Code.

## Mettre en place la dictée

Dicter oblige à prononcer, c'est le meilleur exercice. Mais écrire au clavier
marche aussi très bien.

**macOS**
1. Réglages Système, Clavier, Dictée : active la dictée.
2. Dans Langues, ajoute **Anglais (États-Unis)** ou **Anglais (Royaume-Uni)**.
3. Lance la dictée avec le raccourci (deux fois la touche Contrôle, ou la touche
   micro), puis clique sur l'icône de langue pour passer en anglais.

**Windows 10 et 11**
1. Paramètres, Heure et langue, Langue et région : ajoute **English (United
   States)** avec l'option reconnaissance vocale.
2. Place le curseur dans Claude Code et appuie sur **Windows + H** : la saisie
   vocale s'ouvre.
3. La saisie vocale dicte dans la langue du clavier actif : passe le clavier en
   anglais avec **Windows + Espace** avant de dicter.

**Linux**
Il n'y a pas de dictée intégrée commune à toutes les distributions. Deux options
gratuites qui marchent hors ligne :
- **Speech Note** (Flatpak, sur Flathub) : application de dictée avec des modèles
  anglais ; tu dictes, puis tu colles le texte dans Claude Code ;
- **nerd-dictation** (projet libre sur GitHub, basé sur Vosk) : tape directement
  ce que tu dis dans la fenêtre active.
Sinon, écris au clavier : la correction marche pareil.

La dictée écrit toujours des mots qui existent : si elle écrit « bird » au lieu
de « bug », c'est que la prononciation n'était pas la bonne. Claude le corrige
comme une faute d'orthographe ou de prononciation, ce qui t'aide à travailler les
deux.

### Raccourcis clavier utiles

| Ce que tu veux faire | macOS | Windows |
|---|---|---|
| Dicter dans l'application Claude | **Cmd + D** | voir les réglages de l'application |
| Dicter n'importe où (dictée du système) | deux fois **Contrôle** (réglable) | **Windows + H** |
| Passer la dictée du système en anglais | clic sur l'icône de langue pendant la dictée | **Windows + Espace** (clavier anglais) |
| Écouter un texte sélectionné (une réponse de Claude) | **Option + Échap** | Narrateur (**Windows + Ctrl + Entrée** pour l'allumer) |

- Sur macOS, le raccourci de dictée se choisit dans Réglages Système, Clavier, Dictée,
  Raccourci. Si la touche Fn (ou 🌐) ne lance rien, choisis « Appuyer deux fois sur
  Contrôle ».
- **Option + Échap** doit être activé une fois : Réglages Système, Accessibilité,
  Contenu énoncé, « Énoncer la sélection ». Sélectionne une phrase, puis appuie sur
  le raccourci : le Mac la lit.
- Le raccourci de dictée de l'application Claude peut changer avec les versions :
  regarde dans ses réglages si **Cmd + D** ne fait rien.

## Au quotidien

| Quand | Ce que tu fais | Ce qui se passe |
|---|---|---|
| Toute la journée | Tu écris ou dictes en anglais dans Claude Code | Correction courte, deux voix, ligne dans `erreurs.md`, puis la tâche |
| Le soir | Tu ouvres Claude Code dans le dossier du programme et dis « Evening lesson » | Niveau CECR du jour et suivant, leçon sur tes erreurs du jour, page `soir.html` |
| Après la leçon | Tu dis « Ready » | Séance de 20 phrases et 2 questions, dans Claude Code |
| N'importe quand | Tu ouvres `soir.html` dans ton navigateur | Ton évolution et les leçons passées (boutons pour écouter) |
| N'importe quand | Tu ouvres http://localhost:8080 | Ton évolution et ta leçon du soir |
| De temps en temps | Tu colles le message de « Mettre à jour » | Claude te dit ce qui a changé et te demande si tu veux l'installer |

Tu peux écrire en français quand tu es pressé (jusqu'au niveau A2) : Claude te donne
la version anglaise, et note les plus utiles pour le soir.
Le code, les commandes et les logs collés ne sont jamais corrigés.

## Les fichiers

| Fichier | Rôle | Dans Git ? |
|---|---|---|
| `config/regle-claude.md` | La règle de correction à mettre dans `~/.claude/CLAUDE.md` | oui |
| `config/settings-hook.json` | Exemple de hook pour `~/.claude/settings.json` | oui |
| `hooks/dire-correction.py` | Le hook : dit les deux phrases et remplit le carnet | oui |
| `parler.py` | Dit une phrase à voix haute (macOS, Windows, Linux) | oui |
| `CLAUDE.md` | Instructions de Claude pour ce dossier | oui |
| `SOIR.md` | La procédure complète de la leçon du soir | oui |
| `soir.html` | La page de la leçon et de l'évolution | oui |
| `install.py` | L'installation automatique (tous systèmes) | oui |
| `INSTALLER.md` | La procédure que Claude suit pour l'installation guidée | oui |
| `docker-compose.yml`, `app/` | L'application web (base PostgreSQL + page localhost) | oui |
| `erreurs.example.md`, `donnees.example.js` | Modèles vides | oui |
| `erreurs.md`, `donnees.js`, `historique.csv`, `.voix`, `.voix-fr`, `sauvegardes/` | Tes données personnelles | **non** (`.gitignore`) |

Tes erreurs et ta progression restent sur ta machine. Si tu publies ta propre
version du programme, vérifie avec `git status` qu'aucun de ces fichiers n'apparaît.

## Adapter le programme

- **Autre thème que l'anglais technique** : modifie le paragraphe « Thème »
  de `SOIR.md` et la valeur `objectif` dans `donnees.js`.
- **Correction plus ou moins détaillée** : modifie `config/regle-claude.md`, puis
  la copie dans `~/.claude/CLAUDE.md`.
- **Ton niveau** : dis-le dans `config/regle-claude.md` (par exemple « je suis
  avancé, corrige seulement les tournures peu naturelles »), puis reporte la
  modification dans `~/.claude/CLAUDE.md`.
- **Explications dans une autre langue** : change « en français » dans
  `config/regle-claude.md` et `SOIR.md`. Garde les mots-clés que le hook repère
  (« Tu as écrit / Corrigé / Erreurs » ou « You wrote / Corrected / Mistakes »,
  et les lignes 🗣 et 🔊), et écris dans `.voix-fr` le nom d'une voix de ta langue.
- **Débit de la voix** : variable d'environnement `DEBIT` sur macOS (170 par défaut),
  `DEBIT_WINDOWS` sur Windows (de -10 à 10, -1 par défaut).
- **Dossier ailleurs** : le hook utilise le dossier qui le contient. Pour un autre
  dossier, définis la variable d'environnement `ANGLAIS_DOSSIER`.

## Désinstaller

1. Retire la section « Correction de mon anglais dicté » de `~/.claude/CLAUDE.md`.
2. Retire le hook `dire-correction.py` de `~/.claude/settings.json` (ou remets la
   copie `settings.json.avant-anglais`).
3. Arrête et supprime l'application web, base comprise : `docker compose down -v`
   dans le dossier du programme.
4. Supprime le dossier du programme.

## Ce qui a été testé

Le programme est utilisé au quotidien sur macOS. Sous Windows et Linux, le code
prévu pour la voix et l'installation n'a pas encore été essayé sur une vraie
machine : si quelque chose ne marche pas, ajuste-le dans ta version.

L'application web Docker a été testée sur macOS avec Docker Desktop. Sous Windows et
Linux, elle utilise les mêmes conteneurs et devrait marcher pareil, mais n'a pas
encore été essayée sur une vraie machine.

## Ta version

Ce dépôt n'accepte pas de contributions directes. Pour l'adapter, fais un
**fork** (bouton Fork sur GitHub) : tu as ta propre version, que tu modifies
comme tu veux.

## Licence et crédit

Projet d'origine : https://github.com/thajavola/english-practice-claude-code
(construit avec Claude Code).

Le programme est sous licence MIT : gratuit, tu peux l'utiliser, le modifier et le
partager librement, y compris dans un fork. La seule condition : garder la mention
du projet d'origine, c'est-à-dire le fichier `LICENSE` (avec sa ligne Copyright) dans
toute copie ou version modifiée. Merci aussi de garder le lien vers ce dépôt en
haut de ton README.
