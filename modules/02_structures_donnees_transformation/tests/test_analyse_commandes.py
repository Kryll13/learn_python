"""Tests unitaires servant de spécification pour le Module 02."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mod02_structures.exercices import (
    Commande,
    charger_commandes,
    charger_remises,
    exporter_rapport_json,
    filtrer_commandes_payees,
    top_clients,
    total_ttc_avec_remises,
    total_ttc_par_categorie,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def test_commande_est_immuable_et_calcule_ttc() -> None:
    cmd = Commande(
        identifiant="CMD-999",
        client="Test",
        ville="Paris",
        categorie="Matériel",
        montant_ht=100.0,
        taux_tva=0.2,
        statut="payee",
    )
    assert cmd.montant_ttc == 120.0
    with pytest.raises(AttributeError):
        cmd.statut = "annulee"  # type: ignore[misc]


def test_charger_commandes_et_filtrer_payees() -> None:
    toutes = charger_commandes(DATA_DIR / "commandes.csv")
    assert len(toutes) == 8

    payees = filtrer_commandes_payees(toutes)
    assert len(payees) == 6
    assert all(cmd.statut == "payee" for cmd in payees)


def test_total_ttc_par_categorie_et_remises() -> None:
    payees = filtrer_commandes_payees(charger_commandes(DATA_DIR / "commandes.csv"))
    remises = charger_remises(DATA_DIR / "remises.json")

    par_categorie = total_ttc_par_categorie(payees)
    assert par_categorie == {
        "Matériel": 420.0,
        "Logiciel": 600.0,
        "Périphérique": 60.0,
    }

    assert total_ttc_avec_remises(payees, remises) == 1008.0


def test_top_clients_avec_egalite() -> None:
    payees = filtrer_commandes_payees(charger_commandes(DATA_DIR / "commandes.csv"))
    podium = top_clients(payees, limite=3)

    assert podium == [
        ("Alice Martin", 300.0),
        ("Bob Lefèvre", 300.0),
        ("Chloé Bernard", 300.0),
    ]


def test_exporter_rapport_json_preserve_accents(tmp_path: Path) -> None:
    payees = filtrer_commandes_payees(charger_commandes(DATA_DIR / "commandes.csv"))
    sortie = tmp_path / "rapports" / "synthese.json"

    exporter_rapport_json(payees, sortie)

    contenu_brut = sortie.read_text(encoding="utf-8")
    assert "Matériel" in contenu_brut
    assert "\\u00e9" not in contenu_brut

    donnees = json.loads(contenu_brut)
    assert donnees == {
        "nombre_commandes": 6,
        "total_ttc": 1080.0,
        "par_categorie": {
            "Matériel": 420.0,
            "Logiciel": 600.0,
            "Périphérique": 60.0,
        },
    }
