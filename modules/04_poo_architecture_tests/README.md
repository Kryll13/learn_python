# Module 04 — POO pragmatique, `Protocol`, injection de dépendances & tests `pytest`

## 1. Objectifs pédagogiques

À l'issue de ce module, tu sauras :
- Séparer la logique métier (`ServiceTaches`) du mécanisme de stockage grâce à un `typing.Protocol`.
- Implémenter deux dépôts interchangeables : `DepotMemoire` (rapide en RAM) et `DepotJson` (persistance disque UTF-8).
- Valider les invariants métier (`1 <= priorite <= 3`, unicité de l'identifiant, transition d'état).
- Exploiter des **fixtures `pytest`** et `@pytest.mark.parametrize` pour factoriser des tests clairs.

---

## 2. Analogie : la prise électrique normalisée (`Protocol`)

Un grille-pain n'a pas besoin de savoir si le courant vient d'un barrage, d'un panneau solaire ou d'une batterie portable : il exige simplement une **prise normalisée** (230 V).
- En Python moderne, **`DepotTaches(Protocol)`** joue le rôle de cette prise : tant qu'un objet possède `charger() -> list[Tache]` et `sauvegarder(taches: list[Tache]) -> None`, `ServiceTaches` l'accepte **sans héritage obligatoire**.
- En test unitaire rapide, on branche `DepotMemoire` ; en conditions réelles, on branche `DepotJson`.

---

## 3. Jeu d'essai fourni (`data/`)

- [`data/catalogue_initial.json`](data/catalogue_initial.json) : liste de 4 tâches techniques avec priorités (`1` à `3`), statuts (`"a_faire"`, `"en_cours"`, `"terminee"`) et tags.

---

## 4. Pas à pas

1. Ouvre [`mod04_poo/exercices.py`](mod04_poo/exercices.py) et [`tests/test_gestionnaire_taches.py`](tests/test_gestionnaire_taches.py).
2. Lance les tests du Module 04 :
   ```bat
   uv run pytest modules/04_poo_architecture_tests/tests
   ```
3. Implémente `DepotMemoire`, `DepotJson`, puis les méthodes de `ServiceTaches`.
4. Vérifie le module complet :
   ```bat
   uv run pytest modules/04_poo_architecture_tests/tests
   uv run ruff check modules/04_poo_architecture_tests
   uv run mypy modules/04_poo_architecture_tests
   ```

---

## 5. Pièges Windows 11 à éviter

- **Ne jamais modifier le jeu d'essai `data/catalogue_initial.json` pendant les tests** : copie-le d'abord dans `tmp_path` (`shutil.copy` ou lecture/écriture dans `tmp_path / "taches.json"`) pour garder le dépôt propre dans `git status`.
- **Fichier JSON inexistant au premier démarrage** : `DepotJson.charger()` doit retourner `[]` si `self.chemin` n'existe pas encore, et `DepotJson.sauvegarder()` doit créer `self.chemin.parent` si besoin.
- **Mutation partagée en mémoire** : dans `DepotMemoire`, pense à retourner des copies (ou une nouvelle liste) pour éviter que l'appelant modifie la liste interne par inadvertance sans appeler `sauvegarder()`.

---

## 6. Indices progressifs

<details>
<summary>Indice 1 — Sérialiser et désérialiser des `Tache` en JSON</summary>

`dataclasses.asdict(tache)` convertit une `Tache` en `dict[str, Any]` prêt pour `json.dump(..., ensure_ascii=False, indent=2)`.  
À la lecture (`json.loads`), reconstruis chaque élément via `Tache(identifiant=..., titre=..., priorite=..., statut=..., tags=list(...))`.

</details>

<details>
<summary>Indice 2 — Vérifier les invariants dans `ServiceTaches.ajouter`</summary>

1. Contrôle `1 <= tache.priorite <= 3`, sinon lève `ErreurPrioriteInvalide`.
2. Charge la liste existante via `self._depot.charger()`.
3. Vérifie qu'aucune tâche existante n'a déjà `tache.identifiant`, sinon lève `ErreurTacheExistante`.
4. Ajoute la tâche et appelle `self._depot.sauvegarder(taches)`.

</details>

<details>
<summary>Indice 3 — Filtrer et trier dans `ServiceTaches.lister`</summary>

```python
taches = self._depot.charger()
if statut is not None:
    taches = [t for t in taches if t.statut == statut]
return sorted(taches, key=lambda t: (t.priorite, t.identifiant))
```

</details>

---

## 7. Rituel Git

```bat
git status
git add modules/04_poo_architecture_tests
git commit -m "feat(mod04): complete exercices poo, protocol et persistance json"
git push
```
