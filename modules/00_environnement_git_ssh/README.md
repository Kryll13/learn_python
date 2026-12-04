# Module 00 — Fondamentaux `cmd.exe`, `uv`, Git `--global` & GitHub en SSH

## 1. Objectifs pédagogiques

À l'issue de ce module, tu sauras :
- Te repérer, créer/inspecter des fichiers et lancer des outils dans l'Invite de commandes Windows (**`cmd.exe`**).
- Utiliser un environnement Python isolé avec **`uv`** sans dépendre du `python` global du système.
- Comprendre et vérifier la configuration centrale de Git (**`git config --global`**).
- Créer une clé SSH Ed25519, la charger dans `ssh-agent` et vérifier ta connexion à **GitHub en SSH** (`ssh -T git@github.com`).

---

## 2. Analogie : le poste de pilotage

Imagine que tu prends les commandes d'un nouvel atelier :
- **`cmd.exe`** est ton **tableau de bord** : c'est là que tu te déplaces de dossier en dossier (`cd`), que tu listes ce qui existe (`dir`) et que tu lances tes commandes.
- **`uv` (`.venv`)** est ta **valise d'outils dédiée au projet** : elle contient une version isolée de Python (`3.12+`) et les outils (`pytest`, `ruff`, `mypy`) sans jamais se mélanger aux logiciels installés ailleurs sur Windows (comme QGIS).
- **`git config --global`** est ta **carte d'identité unique** enregistrée une bonne fois pour toutes pour signer tes commits. (Les autres modes de configuration Git comme `--local` ou `--system` sont volontairement mis de côté dans ce parcours.)
- **Ta clé SSH + `ssh-agent`** forment ton **badge d'accès chiffré** pour dialoguer avec GitHub sans retaper de mot de passe.

---

## 3. Étape 1 — Les fondamentaux du Terminal (`cmd.exe`)

Ouvre l'Invite de commandes (`Win + R`, tape `cmd`, puis `Entrée`).

Voici les commandes indispensables à pratiquer dans `cmd.exe` :

```bat
:: 1. Changer de lecteur ET de dossier (/d est obligatoire pour passer de C: à D:)
cd /d D:\dev\learn_python

:: 2. Afficher le contenu du dossier courant
dir

:: 3. Lire un fichier texte directement dans le terminal
type README.md

:: 4. Passer le terminal en UTF-8 pour bien afficher les accents (é, à, €)
chcp 65001

:: 5. Afficher ton dossier utilisateur (%USERPROFILE%) et localiser un programme
echo %USERPROFILE%
where git
where uv
where ssh
```

Trois réflexes qui te feront gagner un temps fou dans `cmd.exe` :
1. **Touche `Tab`** : tape les premières lettres d'un dossier ou fichier (`cd mod` puis `Tab`) pour le compléter automatiquement.
2. **Flèches `Haut` / `Bas`** : rappelle les commandes précédentes sans les retaper.
3. **Guillemets `"..."`** : entoure toujours un chemin qui contient des espaces (ex. `cd "C:\Mes Projets\python"`).

---

## 4. Étape 2 — Environnement Python isolé avec `uv`

Sur ce poste Windows 11, `where python` trouve d'abord `python.bat` (lié à QGIS `3.12.12`) puis le raccourci Windows Store. Pour éviter toute confusion, on passe **toujours** par **`uv`**.

Dans `cmd.exe`, depuis `D:\dev\learn_python` :

```bat
:: Vérifier que Python s'exécute bien dans .venv (doit afficher True)
uv run python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"

:: Lancer les tests de validation du Module 00
uv run pytest modules/00_environnement_git_ssh/tests
```

> **Astuce `cmd.exe` :** si tu préfères activer l'environnement virtuel dans ta session `cmd.exe` plutôt que de préfixer chaque commande par `uv run`, exécute :
> ```bat
> .venv\Scripts\activate.bat
> ```
> Ton invite affiche alors `(.venv) D:\dev\learn_python>`. Pour en sortir, tape `deactivate`.

---

## 5. Étape 3 — Configuration centrale de Git (`git config --global`)

Dans ce parcours, **la configuration globale de Git (`--global`) est centrale** : elle s'applique à tous tes dépôts sur le poste, de façon simple et uniforme.

Commence par **lire** ta configuration globale actuelle (sans rien modifier) :

```bat
git config --global --list
```

Si `user.name` ou `user.email` n'étaient pas encore définis sur un poste neuf, voici les réglages globaux de référence pour Windows + GitHub :

```bat
git config --global user.name "Ton Prénom Nom"
git config --global user.email "ton.email@exemple.fr"
git config --global init.defaultBranch main
git config --global core.autocrlf true
```

> **Note sur les fins de ligne :** avec `core.autocrlf true` sous Windows, le fichier `.gitattributes` présent à la racine du dépôt garantit que les fichiers `.py`, `.md` et `.csv` conservent des fins de ligne propres (`LF`).

---

## 6. Étape 4 — Se connecter à GitHub en SSH

Pour cloner, tirer (`git pull`) et pousser (`git push`) vers GitHub sans mot de passe, suis ces 5 sous-étapes dans `cmd.exe` :

### 4.1 Générer une paire de clés SSH Ed25519 (si tu n'en as pas encore pour GitHub)

```bat
ssh-keygen -t ed25519 -C "ton.email@exemple.fr"
```
Appuie sur `Entrée` pour accepter l'emplacement par défaut (`%USERPROFILE%\.ssh\id_ed25519`), puis choisis éventuellement une phrase secrète.

### 4.2 Activer le service `ssh-agent` sous Windows 11

Dans un **`cmd.exe` ouvert en tant qu'administrateur** (une seule fois sur le poste) :

```bat
sc config ssh-agent start= auto
net start ssh-agent
```

Puis dans ton **`cmd.exe` normal**, ajoute ta clé privée à l'agent et vérifie qu'elle est bien chargée :

```bat
ssh-add "%USERPROFILE%\.ssh\id_ed25519"
ssh-add -l
```

### 4.3 Configurer `%USERPROFILE%\.ssh\config` pour GitHub

Crée ou complète le fichier `%USERPROFILE%\.ssh\config` (par exemple avec `notepad "%USERPROFILE%\.ssh\config"`) :

```sshconfig
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

### 4.4 Ajouter ta clé publique sur GitHub

Affiche ta clé publique dans `cmd.exe` et copie toute la ligne (`ssh-ed25519 AAAA...`) :

```bat
type "%USERPROFILE%\.ssh\id_ed25519.pub"
```

Sur GitHub : **Settings -> SSH and GPG keys -> New SSH key**, colle la clé et enregistre.

### 4.5 Tester la connexion SSH et lier ton dépôt

```bat
ssh -T git@github.com
```
GitHub doit te répondre : `Hi <ton-utilisateur>! You've successfully authenticated, but GitHub does not provide shell access.`

Vérifie les dépôts distants existants avec `git remote -v`. Si le dépôt a déjà un `origin` configuré en SSH (`git@github.com:...`), tu n'as pas besoin d'en ajouter un autre ; sinon (pour un nouveau dépôt GitHub vide), relie-le ainsi :

```bat
git remote add origin git@github.com:<ton-utilisateur>/learn_python.git
git remote -v
```

---

## 7. Pièges fréquents sous Windows 11 (`cmd.exe`)

| Piège | Symptôme | Solution |
| :--- | :--- | :--- |
| **`cd D:\dossier` sans `/d`** | Le lecteur reste bloqué sur `C:\` | Toujours écrire `cd /d D:\dev\learn_python`. |
| **Accents cassés dans `cmd.exe`** | `Ã©` au lieu de `é` | Lancer `chcp 65001` en début de session `cmd.exe`. |
| **`python` global de QGIS** | `ModuleNotFoundError: No module named 'pytest'` | Utiliser `uv run pytest` ou activer `.venv\Scripts\activate.bat`. |
| **Service `ssh-agent` arrêté** | `Error connecting to agent: No such file or directory` | Lancer `sc config ssh-agent start= auto` puis `net start ssh-agent` en admin. |
| **Mauvais format d'URL GitHub** | Demande de mot de passe HTTPS à chaque `push` | Utiliser l'URL SSH `git@github.com:<utilisateur>/<depot>.git` (et non `https://...`). |

---

## 8. Code de diagnostic fourni (`mod00_env/env_audit.py`)

Le module `mod00_env/env_audit.py` fournit quatre fonctions déjà implémentées et testées (en lecture seule, sans modifier ton `~/.gitconfig` ni ton `~/.ssh/`) :
- `is_isolated_venv()` / `get_runtime_info()` : vérifie que le code tourne bien dans `.venv`.
- `validate_global_git_config(...)` : vérifie qu'une configuration Git globale contient bien `user.name` et `user.email`.
- `parse_github_ssh_config(...)` : extrait la configuration `Host github.com` depuis un texte `~/.ssh/config`.
- `build_github_ssh_remote(...)` : construit l'URL SSH canonique `git@github.com:<utilisateur>/<depot>.git`.

---

## 9. Indices progressifs

<details>
<summary>Indice 1 — Vérifier que la valise `uv` est bien active dans `cmd.exe`</summary>

```bat
uv run python -c "import sys; print(sys.prefix); print(sys.base_prefix)"
```
Les deux chemins doivent être différents (`sys.prefix` doit pointer vers `D:\dev\learn_python\.venv`).

</details>

<details>
<summary>Indice 2 — Vérifier le code de retour d'une commande dans `cmd.exe`</summary>

Juste après une commande (`uv run pytest ...` ou `ssh -T git@github.com`), tape :
```bat
echo %ERRORLEVEL%
```
`0` signifie que la commande a réussi sans erreur.

</details>

<details>
<summary>Indice 3 — Vérifier que tout le dépôt est sain avant le Module 01</summary>

```bat
uv run ruff check .
uv run mypy modules
uv run pytest modules/00_environnement_git_ssh/tests
```

</details>

---

## 10. Rituel Git de validation

Une fois les vérifications ci-dessus au vert :

```bat
git status
git add .
git commit -m "chore(mod00): initialise le depot, uv et la config GitHub SSH"
:: Si c'est la première publication d'un dépôt local relié à l'étape 4.5 :
git push -u origin main
```
