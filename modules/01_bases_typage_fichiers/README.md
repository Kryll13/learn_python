# Module 01 — Bases Python modernes, typage, `pathlib` & UTF-8 sous Windows

## 1. Objectifs pédagogiques

À l'issue de ce module, tu sauras :
- Manipuler les chemins de fichiers de manière portable avec `pathlib.Path` sans bricoler des chaînes avec `\`.
- Lire des fichiers texte sous Windows 11 en forçant explicitement `encoding="utf-8"`.
- Structurer des dictionnaires typés avec `TypedDict` et des signatures annotées (`list[...]`, `dict[...]`).
- Écrire des fonctions propres qui ignorent les lignes vides/commentaires et signalent proprement les erreurs.

---

## 2. Analogie : le trieur postal

Imagine un **agent de tri postal** :
- `pathlib.Path` est son **système d'adressage normalisé** : peu importe que l'expéditeur ait écrit `data/inventaire.txt` ou `data\inventaire.txt`, le trieur comprend la même adresse.
- `encoding="utf-8"` est la **table de lecture des caractères** : sans elle sous Windows, les accents (`é`, `à`, `€`) deviennent illisibles dès qu'on ouvre l'enveloppe.
- `TypedDict` est le **bordereau normalisé** où chaque case a un nom et un type précis (`nom: str`, `quantite: int`, `prix_unitaire: float`).

---

## 3. Passerelle Python : lire un squelette et tester ses premières lignes

Si tu découvres Python, commence par tester l'interpréteur interactif dans `cmd.exe` :

```bat
uv run python
```
Tu vois apparaître `>>>`. Tu peux taper `print("Bonjour Python")` ou `2 + 3`, puis taper `exit()` pour revenir à `cmd.exe`.

Dans ce dépôt, chaque exercice se présente sous forme de **fonction typée** dans `exercices.py` :
```python
def calculer_valeur_stock(articles: list[ArticleInventaire]) -> float:
    """Documentation de ce que la fonction doit faire."""
    raise NotImplementedError("À implémenter dans le Module 01.")
```
- `articles: list[ArticleInventaire]` indique le **type attendu en entrée** (une liste d'articles).
- `-> float` indique le **type retourné** (un nombre décimal).
- Remplace la ligne `raise NotImplementedError(...)` par ton code et termine par `return ...`.

---

## 4. Jeux d'essai fournis (`data/`)

- [`data/inventaire_brut.txt`](data/inventaire_brut.txt) : lignes au format `nom;quantite;prix_unitaire`, avec commentaires `#`, lignes vides, espaces parasites et caractères accentués.
- [`data/journal_evenements.txt`](data/journal_evenements.txt) : journal horodaté contenant des entrées `INFO`, `WARN` et `ERROR`.

---

## 5. Pas à pas

1. Ouvre [`mod01_fichiers/exercices.py`](mod01_fichiers/exercices.py) et lis attentivement la docstring de chaque fonction.
2. Ouvre [`tests/test_atelier_fichiers.py`](tests/test_atelier_fichiers.py) : les tests servent de **spécification exacte** du comportement attendu.
3. Lance les tests pour observer l'état initial (`NotImplementedError`) :
   ```bat
   uv run pytest modules/01_bases_typage_fichiers/tests
   ```
4. Implémente les fonctions une par une dans `exercices.py`, puis relance :
   ```bat
   uv run pytest modules/01_bases_typage_fichiers/tests
   uv run ruff check modules/01_bases_typage_fichiers
   uv run mypy modules/01_bases_typage_fichiers
   ```

---

## 6. Pièges Windows 11 à éviter

- **Oublier `encoding="utf-8"` dans `open()` ou `Path.read_text()`** : sous Windows (`cmd.exe`), l'encodage par défaut de Python peut être `cp1252` (ou `cp850` en console). Précise **toujours** `encoding="utf-8"`.
- **Échapper des `\` dans une chaîne littérale** : `"C:\temp\notes.txt"` interprète `\t` comme une tabulation et `\n` comme un retour à la ligne ! Utilise `Path("C:/temp/notes.txt")` ou `r"C:\temp\notes.txt"`.
- **Utiliser `+` pour assembler des chemins** : utilise toujours l'opérateur `/` de `Path` (`dossier / "fichier.txt"`).

---

## 7. Indices progressifs

<details>
<summary>Indice 1 — Normaliser un chemin et lire un fichier en UTF-8</summary>

`nettoye = brut.strip()` puis vérifie `if not nettoye: raise ValueError(...)` avant de retourner `Path(nettoye)` (qui gère `/` comme `\`).  
Pour lire un fichier ligne par ligne :
```python
with chemin.open("r", encoding="utf-8") as fichier:
    for ligne in fichier:
        ...
```
</details>

<details>
<summary>Indice 2 — Découper une ligne d'inventaire proprement</summary>

1. `propre = ligne.strip()`
2. Si `not propre or propre.startswith("#")`, passe à la ligne suivante (`continue`).
3. `morceaux = [part.strip() for part in propre.split(";")]` — vérifie que `len(morceaux) == 3`, sinon lève `ValueError`.
4. Convertis `int(morceaux[1])` et `float(morceaux[2])`.

</details>

<details>
<summary>Indice 3 — Compter les niveaux de logs</summary>

Chaque ligne non vide du journal a la forme `[2026-12-01 09:00:00] INFO Message...`.  
Après avoir trouvé la fin du crochet `]`, le mot juste après est le niveau (`INFO`, `WARN`, `ERROR`). `collections.Counter` ou un `dict[str, int]` fait parfaitement l'affaire !

</details>

---

## 8. Rituel Git

Une fois tous les tests, `ruff` et `mypy` au vert sur le Module 01 :

```bat
git status
git add modules/01_bases_typage_fichiers
git commit -m "feat(mod01): complete exercices typage, pathlib et UTF-8"
git push
```
