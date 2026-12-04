"""Tests unitaires servant de spécification pour le Module 04."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from mod04_poo.exercices import (
    DepotJson,
    DepotMemoire,
    ErreurPrioriteInvalide,
    ErreurTacheExistante,
    ErreurTacheIntrouvable,
    ServiceTaches,
    StatutTache,
    Tache,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@pytest.fixture
def service_memoire() -> ServiceTaches:
    depot = DepotMemoire(
        [
            Tache(identifiant="T-02", titre="Écrire tests", priorite=2, statut="en_cours"),
            Tache(identifiant="T-01", titre="Initialiser uv", priorite=1, statut="terminee"),
            Tache(identifiant="T-03", titre="Nettoyer lint", priorite=1, statut="a_faire"),
        ]
    )
    return ServiceTaches(depot)


def test_lister_trie_par_priorite_puis_identifiant(service_memoire: ServiceTaches) -> None:
    toutes = service_memoire.lister()
    assert [t.identifiant for t in toutes] == ["T-01", "T-03", "T-02"]


@pytest.mark.parametrize(
    ("statut", "attendus"),
    [
        ("a_faire", ["T-03"]),
        ("en_cours", ["T-02"]),
        ("terminee", ["T-01"]),
    ],
)
def test_lister_filtre_par_statut(
    service_memoire: ServiceTaches,
    statut: StatutTache,
    attendus: list[str],
) -> None:
    resultat = service_memoire.lister(statut=statut)
    assert [t.identifiant for t in resultat] == attendus


@pytest.mark.parametrize("priorite_invalide", [0, -1, 4, 99])
def test_ajouter_rejette_priorite_hors_bornes(
    service_memoire: ServiceTaches,
    priorite_invalide: int,
) -> None:
    with pytest.raises(ErreurPrioriteInvalide):
        service_memoire.ajouter(
            Tache(identifiant="T-99", titre="Invalide", priorite=priorite_invalide)
        )


def test_ajouter_rejette_doublon_identifiant(service_memoire: ServiceTaches) -> None:
    with pytest.raises(ErreurTacheExistante):
        service_memoire.ajouter(Tache(identifiant="T-01", titre="Doublon", priorite=1))


def test_terminer_tache_et_erreur_si_absente(service_memoire: ServiceTaches) -> None:
    tache = service_memoire.terminer("T-03")
    assert tache.statut == "terminee"
    assert service_memoire.compter_par_statut() == {"terminee": 2, "en_cours": 1}

    with pytest.raises(ErreurTacheIntrouvable):
        service_memoire.terminer("INCONNU")


def test_depot_json_avec_catalogue_initial(tmp_path: Path) -> None:
    copie_json = tmp_path / "catalogue.json"
    shutil.copy(DATA_DIR / "catalogue_initial.json", copie_json)

    service = ServiceTaches(DepotJson(copie_json))
    assert len(service.lister()) == 4

    service.ajouter(
        Tache(
            identifiant="T-05",
            titre="Réviser les protocoles",
            priorite=2,
            tags=["python", "architecture"],
        )
    )

    # Rechargement depuis le disque pour vérifier la persistance réelle
    service_relu = ServiceTaches(DepotJson(copie_json))
    toutes = service_relu.lister()
    assert len(toutes) == 5
    assert "T-05" in [t.identifiant for t in toutes]

    contenu_brut = copie_json.read_text(encoding="utf-8")
    assert "Réviser les protocoles" in contenu_brut
    assert "\\u00e9" not in contenu_brut


def test_depot_json_fichier_absent_retourne_liste_vide(tmp_path: Path) -> None:
    depot = DepotJson(tmp_path / "sous_dossier" / "nouveau.json")
    assert depot.charger() == []
    depot.sauvegarder([Tache(identifiant="T-01", titre="Créée", priorite=1)])
    assert len(depot.charger()) == 1
