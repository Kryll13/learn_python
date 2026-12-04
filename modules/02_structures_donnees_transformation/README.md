# Module 02 — Structures de données, `dataclasses`, compréhensions, CSV & JSON

## 1. Objectifs pédagogiques

À l'issue de ce module, tu sauras :
- Modéliser des données métier immuables avec `@dataclass(frozen=True)` et des propriétés calculées.
- Transformer et filtrer des collections avec des compréhensions de listes et de dictionnaires.
- Lire des fichiers CSV sous Windows sans le bug de double saut de ligne (`newline=""`, `encoding="utf-8"`).
- Lire et écrire du JSON lisible avec accents préservés (`ensure_ascii=False`, `indent=2`).
- Trier avec des clés composites déterministes (`sorted(..., key=...)`).

---

## 2. Analogie : la chaîne logistique d'un entrepôt

Imagine la salle d'expédition d'un entrepôt :
- Chaque bon de commande est une **fiche plastifiée** (`@dataclass(frozen=True)`) qu'on ne gribouille pas au stylo une fois imprimée.
- On trie les fiches sur le tapis roulant : on écarte les commandes annulées ou en attente, on regroupe par rayon (`dict[str, float]`), on établit le podium des clients et on imprime le **manifeste JSON** du jour.

---

## 3. Jeux d'essai fournis (`data/`)

- [`data/commandes.csv`](data/commandes.csv) : 8 commandes clients (avec accents, statuts `payee`, `annulee`, `en_attente`, et montants HT/TVA).
- [`data/remises.json`](data/remises.json) : grille de remises par catégorie (`0.10` pour `10 %`, etc.).

---

## 4. Pas à pas

1. Ouvre [`mod02_structures/exercices.py`](mod02_structures/exercices.py) et [`tests/test_analyse_commandes.py`](tests/test_analyse_commandes.py).
2. Exécute les tests pour voir le cahier des charges initial :
   ```bat
   uv run pytest modules/02_structures_donnees_transformation/tests
   ```
3. Implémente `Commande.montant_ttc` puis chaque fonction dans l'ordre du fichier.
4. Valide les tests, le linter et `mypy` :
   ```bat
   uv run pytest modules/02_structures_donnees_transformation/tests
   uv run ruff check modules/02_structures_donnees_transformation
   uv run mypy modules/02_structures_donnees_transformation
   ```

---

## 5. Pièges Windows 11 à éviter

- **Le bug classique du module `csv` sous Windows (`newline=""`)** : si tu ouvres un fichier CSV sans `newline=""`, `csv.writer` écrit `\r\n` et Windows transforme `\n` en `\r\n`, produisant `\r\r\n` (des lignes vides intercalées). Utilise toujours `open(chemin, "r", encoding="utf-8", newline="")`.
- **`json.dump(..., ensure_ascii=False)`** : par défaut, `json.dump` échappe les accents (`"Matériel"` devient `"Mat\u00e9riel"`). Mets `ensure_ascii=False` pour garder un fichier UTF-8 lisible par des humains.
- **Précision flottante** : `100.0 * 1.2` peut donner `119.99999999999999` en virgule flottante binaire. Pense à `round(..., 2)` sur les montants retournés.

---

## 6. Indices progressifs

<details>
<summary>Indice 1 — Lire le CSV avec `csv.DictReader`</summary>

```python
with chemin_csv.open("r", encoding="utf-8", newline="") as fichier:
    lecteur = csv.DictReader(fichier)
    for ligne in lecteur:
        ...
```
Pense à convertir `float(ligne["montant_ht"])` et `float(ligne["taux_tva"])`.

</details>

<details>
<summary>Indice 2 — Tri décroissant sur le montant puis croissant alphabétique</summary>

Pour trier des paires `(client, total)` par total décroissant puis par nom croissant en cas d'égalité :
```python
sorted(totaux.items(), key=lambda item: (-item[1], item[0]))
```
Le signe `-` inverse l'ordre numérique sans inverser l'ordre alphabétique de `item[0]`.

</details>

<details>
<summary>Indice 3 — Exporter le rapport JSON proprement</summary>

Crée un dictionnaire avec les clés exactes attendues par les tests (`nombre_commandes`, `total_ttc`, `par_categorie`), assure-toi que le dossier parent existe (`chemin_sortie.parent.mkdir(parents=True, exist_ok=True)`), puis écris avec `json.dump(..., ensure_ascii=False, indent=2)`.

</details>

---

## 7. Rituel Git

```bat
git status
git add modules/02_structures_donnees_transformation
git commit -m "feat(mod02): complete exercices dataclasses, csv et json"
git push
```
