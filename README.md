# Apprendre Python moderne par la pratique (Windows 11 / `cmd.exe`)

Ce dépôt est un parcours progressif d'apprentissage de **Python 3.12+** sous **Windows 11**, en commençant par les bases du Terminal (**Invite de commandes `cmd.exe`**), **`uv`**, et **Git (`--global`) connecté à GitHub en SSH**.

> **Nouveau sur cet environnement ?** Commence par lire l'[Introduction à l'environnement de travail](docs/introduction.md) (Windows 11, `cmd.exe`, `uv`, Git & SSH).

Chaque module combine :
- **Une approche pédagogique** : analogies concrètes, pas à pas dans `cmd.exe`, pièges Windows, indices progressifs et rituel Git.
- **Une exigence d'ingénierie** : environnement isolé via `uv`, code typé (`mypy --strict`), lint propre dès le départ (`ruff`), jeux d'essai réalistes et tests unitaires (`pytest`) servant de spécification exécutable.

---

## Audit initial de l'environnement (constat réel sans modification globale)

Lors de la création du dépôt, l'environnement réel du poste a été audité en lecture seule (aucun fichier global de l'utilisateur n'a été modifié) :

| Outil / Paramètre | Constat sur ce poste | Impact pour le parcours |
| :--- | :--- | :--- |
| **OS & Terminal** | Windows 11 (Build `26100`), `cmd.exe` (page de codes par défaut `850`) | Dans `cmd.exe`, lance `chcp 65001` pour afficher correctement les accents UTF-8 et utilise `uv run` (ou `.venv\Scripts\activate.bat`). |
| **Gestionnaire Python** | `uv 0.13.8` (`C:\Users\Philippe\.local\bin\uv.exe`) | Isole le projet dans `.venv` avec `CPython 3.12+` (`3.14.7` sur ce poste) géré par `uv`. |
| **Piège `PATH` détecté** | `where python` trouve d'abord `.local\bin\python.bat` (QGIS `3.12.12`) puis `WindowsApps\python.exe` ; `py` et `pip` globaux sont absents | **Ne jamais lancer `python` nu** : toujours passer par `uv run python` / `uv run pytest` ou activer `.venv\Scripts\activate.bat`. |
| **Git** | `git version 2.56.0.windows.3` | La **configuration globale** (`git config --global`) est la référence centrale du poste (`user.name`, `user.email`, `init.defaultBranch=main`, `core.autocrlf=true`). Les autres scopes sont volontairement laissés de côté. |
| **OpenSSH** | `OpenSSH_for_Windows_9.5p2` (`C:\Windows\System32\OpenSSH\ssh.exe` et `ssh-agent.exe`) | Sert à authentifier Git auprès de **GitHub en SSH** (`ssh -T git@github.com`). |

---

## Carte des modules

| Module | Dossier | Thème principal | État initial des tests |
| :--- | :--- | :--- | :--- |
| **Module 00** | [`modules/00_environnement_git_ssh`](modules/00_environnement_git_ssh/README.md) | Fondamentaux `cmd.exe`, environnement isolé `uv`, Git `--global` & connexion GitHub en SSH | **Passent (100 %)** |
| **Module 01** | [`modules/01_bases_typage_fichiers`](modules/01_bases_typage_fichiers/README.md) | Bases Python 3.12+, annotations de type (`TypedDict`), `pathlib.Path`, lecture texte UTF-8 | Squelettes à compléter |
| **Module 02** | [`modules/02_structures_donnees_transformation`](modules/02_structures_donnees_transformation/README.md) | `dataclasses`, compréhensions, regroupements, tris, CSV (`newline=""`) et JSON (`ensure_ascii=False`) | Squelettes à compléter |
| **Module 03** | [`modules/03_fonctions_erreurs_robustesse`](modules/03_fonctions_erreurs_robustesse/README.md) | Fonctions pures, exceptions métier, flux/générateurs JSONL et CLI testable (`argparse`) | Squelettes à compléter |
| **Module 04** | [`modules/04_poo_architecture_tests`](modules/04_poo_architecture_tests/README.md) | POO pragmatique, `Protocol`, injection de dépendances, persistance JSON et tests avancés `pytest` | Squelettes à compléter |

---

## Commandes essentielles (`cmd.exe`)

Depuis le dossier `D:\dev\learn_python` (`cd /d D:\dev\learn_python`) :

```bat
:: Passer la console en UTF-8 (accents propres)
chcp 65001

:: Vérifier le Module 00 (doit passer immédiatement)
uv run pytest modules/00_environnement_git_ssh/tests

:: Vérifier le linter et le formatage (0 erreur attendue)
uv run ruff check .
uv run ruff format --check .

:: Vérifier le typage statique strict
uv run mypy modules

:: Collecter tous les tests (vérifier qu'aucun import ne casse)
uv run pytest --collect-only

:: Travailler sur un module précis (exemple : Module 01)
uv run pytest modules/01_bases_typage_fichiers/tests
```

---

## Rituel Git de fin de module

À la fin de chaque module, une fois `ruff`, `mypy` et `pytest` au vert :

```bat
git status
git diff
git add modules/<nom_du_module>
git commit -m "feat(modXX): termine les exercices du module XX"
git push
```
