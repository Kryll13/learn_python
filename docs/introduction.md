# Introduction à l'environnement de travail : Windows 11, `cmd.exe`, `uv`, Git & SSH

Bienvenue ! Avant d'écrire tes premières lignes de Python, ce guide te présente **les cinq briques** de ton environnement de travail et comment elles s'emboîtent au quotidien.

> **En une phrase :** tu pilotes ton ordinateur depuis **`cmd.exe`**, tu exécutes Python dans une valise isolée gérée par **`uv`**, tu sauvegardes l'historique de ton code avec **Git** (configuré en `--global`) et tu l'envoies en toute sécurité vers **GitHub** grâce à **SSH**.

---

## Vue d'ensemble : qui fait quoi ?

| Outil | Rôle dans le projet | Analogie |
| :--- | :--- | :--- |
| **Windows 11** | Le système d'exploitation qui héberge tes fichiers et programmes | Le bâtiment et les bureaux |
| **Terminal (`cmd.exe`)** | L'interface texte pour te déplacer et lancer des commandes | Le tableau de bord |
| **`uv`** | Le gestionnaire qui installe Python (`3.12+`) et tes outils dans `.venv` | Une valise d'outils scellée par projet |
| **Git (`--global`)** | Le système qui enregistre chaque étape propre de ton code (commits) | Une machine à remonter le temps |
| **SSH** | Le protocole chiffré qui prouve ton identité auprès de GitHub | Un badge d'accès sans mot de passe |

---

## 1. Windows 11 : les bons réflexes pour développer

Sous Windows 11, trois détails piègent presque tous les débutants :

1. **Les lecteurs (`C:` vs `D:`) et le séparateur `\`**
   - Ton dossier utilisateur se trouve sur `C:\Users\<TonNom>` (accessible via `%USERPROFILE%`).
   - Ce dépôt est sur un autre lecteur : `D:\dev\learn_python`.
   - En Python (`pathlib.Path`) et dans Git, le slash `/` fonctionne aussi bien que `\`, sans problème d'échappement.
2. **Les espaces dans les noms de chemins**
   - Dès qu'un chemin contient un espace (ex. `C:\Program Files\Git`), entoure-le de guillemets doubles `"..."` dans le terminal.
3. **L'encodage des accents (UTF-8)**
   - Windows utilise historiquement d'anciens encodages (`CP850` en console, `CP1252` par défaut dans certains programmes), alors que Python moderne et le web utilisent **UTF-8**.
   - On règle cela à deux endroits : `chcp 65001` dans `cmd.exe`, et `encoding="utf-8"` dans notre code Python.

### Ce que Windows 11 apporte (Avantages)
- **Outillage natif complet** : OpenSSH est déjà intégré (`C:\Windows\System32\OpenSSH`), tout comme le support direct des outils CLI (`git`, `uv`).
- **Écosystème familier** : éditeur (VS Code), explorateur et terminal fonctionnent côte à côte sur tes dépôts locaux (`D:\dev\...`).

### Ce qu'il faut garder en tête (Inconvénients)
- **Fins de ligne et encodage** : différence `CRLF` (`\r\n`) vs `LF` (`\n`) et page de codes `850` / `cp1252` par défaut au lieu d'UTF-8 (`chcp 65001` et `encoding="utf-8"` nécessaires).
- **Casse et synchronisation OneDrive** : Windows ignore les majuscules/minuscules dans les noms de fichiers (contrairement à Linux/GitHub), et placer un dépôt dans OneDrive provoque souvent des conflits de verrouillage (préférer `D:\dev\...`).

---

## 2. Le Terminal Windows (`cmd.exe`)

L'Invite de commandes (`cmd.exe`) te permet de parler directement au système. Pour l'ouvrir : appuie sur `Win + R`, tape `cmd`, puis valide avec `Entrée`.

### Les 8 commandes essentielles

```bat
:: Passer le terminal en UTF-8 (accents propres)
chcp 65001

:: Aller sur le dossier du projet (/d est indispensable pour changer de lecteur C: -> D:)
cd /d D:\dev\learn_python

:: Lister les fichiers et sous-dossiers
dir

:: Remonter d'un dossier
cd ..

:: Créer un nouveau dossier
mkdir mon_dossier

:: Afficher le contenu d'un fichier texte
type README.md

:: Savoir quel programme Windows lance réellement quand tu tapes un nom
where uv
where git
where ssh

:: Afficher ton dossier personnel ou le code de retour (0 = succès) de la dernière commande
echo %USERPROFILE%
echo %ERRORLEVEL%
```

### Raccourcis indispensables dans `cmd.exe`
- **`Tab`** : complète automatiquement le nom d'un dossier ou d'un fichier déjà commencé.
- **`Flèche Haut` / `Flèche Bas`** : rappelle les commandes tapées précédemment.
- **`Ctrl + C`** : interrompt proprement une commande bloquée ou trop longue.

### Ce que `cmd.exe` règle (Avantages)
- **Zéro blocage au démarrage** : disponible immédiatement sur tout Windows, sans restriction `ExecutionPolicy` lorsque tu lances `.venv\Scripts\activate.bat`.
- **Exécution directe et scriptable** : contrôle précis des commandes lancées, affichage immédiat des erreurs et code de sortie vérifiable (`%ERRORLEVEL%`).

### Ce qu'il faut garder en tête (Inconvénients)
- **Syntaxe datée et peu tolérante** : `cd /d` obligatoire pour changer de lecteur, commandes différentes de Linux (`dir`, `type`, `del` au lieu de `ls`, `cat`, `rm`), et variables `%VAR%` peu pratiques.
- **Encodage et espaces** : démarre en page de codes `850` (accents cassés sans `chcp 65001`) et exige des guillemets `"..."` autour de tout chemin contenant un espace.

---

## 3. `uv` : ton environnement Python isolé

### Pourquoi ne pas simplement taper `python` ?
Sur un poste Windows 11 où plusieurs logiciels coexistent, taper `python` tout court peut lancer le mauvais interpréteur. Lors de l'audit de ce poste, `where python` trouve d'abord `C:\Users\Philippe\.local\bin\python.bat` (lié à QGIS `3.12.12`) puis un raccourci du Microsoft Store.

**`uv`** résout ce problème définitivement :
- Il crée un dossier caché **`.venv`** dans `D:\dev\learn_python` avec une version propre de Python (**`CPython 3.12+`**, `3.14.7` sur ce poste) et les outils du projet (`pytest`, `ruff`, `mypy`).
- Tes autres logiciels Windows ne sont jamais modifiés.

### Comment utiliser `uv` au quotidien dans `cmd.exe`

```bat
:: Installer ou synchroniser les outils déclarés dans pyproject.toml (déjà fait ici)
uv sync

:: Lancer Python dans la valise isolée .venv
uv run python --version

:: Lancer les tests automatisés d'un module
uv run pytest modules/00_environnement_git_ssh/tests

:: Vérifier la propreté du code (linter + typage)
uv run ruff check .
uv run mypy modules
```

> **Option alternative dans `cmd.exe` :** tu peux aussi « entrer » dans la valise une fois pour toutes dans ta fenêtre avec `.venv\Scripts\activate.bat` (et en sortir avec `deactivate`). L'invite affiche alors `(.venv) D:\dev\learn_python>`.

### Ce que `uv` règle (Avantages)
- **Zéro conflit** : chaque projet a son propre `.venv` et sa propre version de Python.
- **Fini le « ça marche sur ma machine »** : le fichier `uv.lock` fige toutes les dépendances pour reproduire l'environnement à l'identique partout.
- **Droits propres** : tout s'installe dans l'espace utilisateur (aucun droit administrateur requis) avec vérification cryptographique des paquets.
- **Nettoyage instantané** : désinstallation propre (`uv remove`) et recréation d'un environnement cassé en quelques secondes.

### Ce qu'il faut garder en tête (Inconvénients)
- **Nouveaux réflexes** : lancer ses scripts avec `uv run` et penser à exclure `.venv` de Git (`.gitignore`) et de OneDrive.
- **Pas une barrière de sécurité absolue** : `uv` isole les paquets Python, mais n'empêche pas un paquet malveillant d'accéder à tes fichiers Windows (contrairement à Docker) et ne gère pas les dépendances système externes.
- **Petits frottements Windows** : un cache global à nettoyer ponctuellement (`uv cache prune`), des fichiers parfois verrouillés si VS Code reste ouvert, et un réglage possible derrière un proxy d'entreprise (`--native-tls`).

---

## 4. Git (`--global`) : enregistrer ton historique proprement

Git enregistre des « instantanés » datés et commentés (**commits**) de ton dossier. Ainsi, si tu casses quelque chose, tu peux toujours comparer (`git diff`) ou revenir en arrière.

### Une seule configuration centrale : `--global`
Dans ce parcours, on garde les choses simples : **ta configuration `--global` (stockée dans `%USERPROFILE%\.gitconfig`) sert pour tous tes dépôts**. Les autres modes de configuration Git sont volontairement mis de côté.

```bat
:: Voir ta configuration globale actuelle
git config --global --list

:: Renseigner ton nom et ton e-mail (à faire une fois par machine)
git config --global user.name "Ton Prénom Nom"
git config --global user.email "ton.email@exemple.fr"
git config --global init.defaultBranch main
git config --global core.autocrlf true
```

### Le cycle Git en 4 commandes

```bat
:: 1. Voir quels fichiers ont changé
git status

:: 2. Préparer les fichiers à enregistrer
git add modules/01_bases_typage_fichiers

:: 3. Créer un point de sauvegarde nommé
git commit -m "feat(mod01): termine les exercices du module 01"

:: 4. Envoyer tes commits vers GitHub
git push
```

Pour consulter les derniers commits enregistrés : `git log --oneline -n 5`.

### Ce que Git (`--global`) règle (Avantages)
- **Historique complet et réversible** : chaque `commit` fige un état vérifié du projet ; tu peux comparer (`git diff`) ou revenir en arrière sans craindre de tout casser.
- **Simplicité d'une configuration centrale** : avec `--global`, une seule identité (`user.name`, `user.email`) et les mêmes règles s'appliquent automatiquement à tous tes dépôts.

### Ce que Git (`--global`) impose de garder en tête (Inconvénients)
- **Pas une sauvegarde cloud automatique** : `git commit` reste uniquement sur ton disque tant que tu n'as pas exécuté `git push`.
- **Vigilance sur `.gitignore` et les secrets** : sans `.gitignore` adapté, `.venv/`, fichiers temporaires ou mots de passe peuvent être suivis par erreur ; de plus, avec `--global` seul, tous tes dépôts partagent la même identité.

---

## 5. SSH : se connecter à GitHub sans mot de passe

Pour que `git push` et `git pull` communiquent avec GitHub de façon sécurisée sans te demander de mot de passe à chaque fois, on utilise **SSH** :
1. **Une paire de clés Ed25519** (`ssh-keygen -t ed25519`) :
   - La **clé privée** (`id_ed25519`) reste secrète sur ton PC.
   - La **clé publique** (`id_ed25519.pub`) est copiée dans ton compte GitHub (*Settings -> SSH and GPG keys*).
2. **Le service Windows `ssh-agent`** :
   - Il garde ta clé prête en mémoire (`sc config ssh-agent start= auto` puis `net start ssh-agent` en administrateur, puis `ssh-add "%USERPROFILE%\.ssh\id_ed25519"`).
3. **Le fichier `%USERPROFILE%\.ssh\config`** :
   - Il indique automatiquement quelle clé présenter à `github.com` (`IdentityFile ~/.ssh/id_ed25519` et `IdentitiesOnly yes`).
4. **Le test de connexion** :
   ```bat
   ssh -T git@github.com
   ```
   Si GitHub te salue par ton nom d'utilisateur, la connexion SSH est opérationnelle !

### Ce que SSH règle (Avantages)
- **Sécurité sans mot de passe** : authentification cryptographique robuste (`Ed25519`) sans saisir ni exposer de mot de passe ou de jeton à chaque `git push`.
- **Fluidité avec `ssh-agent`** : une fois ta clé enregistrée dans le service Windows, toutes tes commandes Git vers GitHub deviennent transparentes.

### Ce qu'il faut garder en tête (Inconvénients)
- **Mise en route en deux temps** : activer le service `ssh-agent` demande une première exécution en administrateur (`sc config` / `net start`), et la clé publique (`.pub`) doit être copiée sur GitHub.
- **Pare-feu et protection de la clé privée** : certains réseaux d'entreprise bloquent le port SSH `22`, et ta clé privée (`id_ed25519`) ne doit jamais être partagée ni commitée dans un dépôt.

---

## Check-list avant de commencer le Module 00

Ouvre `cmd.exe` et exécute ces 5 commandes depuis `D:\dev\learn_python` :

```bat
cd /d D:\dev\learn_python
chcp 65001
uv run pytest modules/00_environnement_git_ssh/tests
uv run ruff check .
git config --global --list
```

- Les tests du Module 00 doivent afficher **`9 passed`**.
- `ruff check .` doit afficher **`All checks passed!`**.

Tu es prêt pour la mise en pratique détaillée dans le **[Module 00](modules/00_environnement_git_ssh/README.md)**, puis pour tes premiers exercices Python dans le **[Module 01](modules/01_bases_typage_fichiers/README.md)** !
