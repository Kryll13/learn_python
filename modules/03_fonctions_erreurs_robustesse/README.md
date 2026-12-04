# Module 03 — Fonctions, exceptions métier, flux JSONL & CLI `argparse`

## 1. Objectifs pédagogiques

À l'issue de ce module, tu sauras :
- Concevoir des exceptions métier explicites héritant de `ValueError` pour distinguer une erreur de format d'une erreur de règle métier.
- Traiter un flux ligne à ligne (`Iterable[str]`) sans charger inutilement tout le fichier en mémoire.
- Isoler les lignes corrompues dans un rapport d'erreurs au lieu de faire planter tout le traitement.
- Écrire une interface en ligne de commande (`argparse`) proprement testable via `main(argv: list[str] | None = None) -> int`.

---

## 2. Analogie : le contrôleur qualité et le guichet

Imagine une **chaîne de contrôle qualité** dans un centre de tri :
- Les colis arrivent un par un sur le tapis (`Iterable[str]`).
- Si l'étiquette est illisible (`ErreurFormatLigne`), ou si le contenu est interdit (`ErreurRegleMetier`), on ne bloque pas toute l'usine : on dépose le colis sur le tapis des anomalies avec un motif numéroté (`"Ligne 3: ..."`), et on continue.
- Le guichet d'accueil (`main(argv)`) lit les arguments passés dans `cmd.exe`, appelle la logique métier pure et renvoie un code de sortie clair (`0` ou `2`).

---

## 3. Jeu d'essai fourni (`data/`)

- [`data/transactions.jsonl`](data/transactions.jsonl) : flux JSON Lines (1 objet JSON par ligne) contenant :
  - 4 transactions valides (`EUR`, `USD`, `GBP`),
  - 2 erreurs de format (JSON cassé, champs obligatoires manquants),
  - 2 erreurs métier (montant négatif, devise non autorisée `JPY`).

---

## 4. Pas à pas

1. Lis [`mod03_fonctions/exercices.py`](mod03_fonctions/exercices.py) et [`tests/test_validateur_flux.py`](tests/test_validateur_flux.py).
2. Lance les tests du Module 03 :
   ```bat
   uv run pytest modules/03_fonctions_erreurs_robustesse/tests
   ```
3. Implémente `parser_transaction`, `valider_flux`, `agreger_par_devise`, puis `main`.
4. Teste aussi ta CLI directement dans `cmd.exe` une fois terminée :
   ```bat
   uv run python modules/03_fonctions_erreurs_robustesse/mod03_fonctions/exercices.py modules/03_fonctions_erreurs_robustesse/data/transactions.jsonl
   echo %ERRORLEVEL%
   ```
5. Vérifie `pytest`, `ruff` et `mypy` :
   ```bat
   uv run pytest modules/03_fonctions_erreurs_robustesse/tests
   uv run ruff check modules/03_fonctions_erreurs_robustesse
   uv run mypy modules/03_fonctions_erreurs_robustesse
   ```

---

## 5. Pièges Windows 11 à éviter

- **Chemins avec espaces dans `cmd.exe`** : si l'utilisateur lance `... "C:\Mes Documents\flux.jsonl"`, `argparse` reçoit correctement la chaîne complète si elle est entre guillemets dans `cmd.exe`, mais `Path(args.fichier)` reste indispensable pour l'ouvrir proprement.
- **Tester `main()` sans lancer de sous-processus** : ne lis jamais `sys.argv` directement à l'intérieur de ta logique ; passe `argv` à `parser.parse_args(argv)`. Ainsi `pytest` peut appeler `main([str(chemin)])` en quelques millisecondes et vérifier `capsys`.
- **Vérifier `%ERRORLEVEL%` sous `cmd.exe`** : juste après l'exécution d'une commande, `echo %ERRORLEVEL%` affiche le code de retour entier exact (`0`, `2`, etc.) du programme.

---

## 6. Indices progressifs

<details>
<summary>Indice 1 — Distinguer `ErreurFormatLigne` et `ErreurRegleMetier` dans `parser_transaction`</summary>

1. Enveloppe `json.loads(ligne)` dans `try ... except json.JSONDecodeError as exc: raise ErreurFormatLigne(...) from exc`.
2. Vérifie que le résultat est bien un `dict` et que les clés `{"id", "compte", "montant", "devise"}` sont présentes ; sinon lève `ErreurFormatLigne`.
3. Vérifie ensuite que `montant > 0` et `devise in DEVISES_AUTORISEES` ; sinon lève `ErreurRegleMetier`.

</details>

<details>
<summary>Indice 2 — Numéroter les lignes dans `valider_flux`</summary>

Utilise `enumerate(lignes, start=1)`. Si `not ligne.strip()`, ignore la ligne vide sans la compter comme erreur, tout en conservant le vrai numéro de ligne du fichier !

</details>

<details>
<summary>Indice 3 — Implémenter `main(argv)` proprement</summary>

```python
parser = argparse.ArgumentParser(description="Valide un flux JSONL de transactions.")
parser.add_argument("fichier", type=Path, help="Chemin du fichier JSONL à analyser.")
args = parser.parse_args(argv)
```
Si `not args.fichier.is_file()`, affiche un message sur `sys.stderr` et retourne `2`. Sinon, ouvre en UTF-8, appelle `valider_flux` et `agreger_par_devise`, affiche le résumé sur `stdout`, et retourne `0`.

</details>

---

## 7. Rituel Git

```bat
git status
git add modules/03_fonctions_erreurs_robustesse
git commit -m "feat(mod03): complete exercices exceptions, flux jsonl et cli"
git push
```
