"""Tests unitaires servant de spécification pour le Module 03."""

from __future__ import annotations

from pathlib import Path

import pytest

from mod03_fonctions.exercices import (
    ErreurFormatLigne,
    ErreurRegleMetier,
    Transaction,
    agreger_par_devise,
    main,
    parser_transaction,
    valider_flux,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def test_parser_transaction_valide() -> None:
    tx = parser_transaction(
        '{"id": "TX-10", "compte": "FR-1", "montant": 99.5, "devise": "eur"}',
        numero_ligne=1,
    )
    assert tx == Transaction(identifiant="TX-10", compte="FR-1", montant=99.5, devise="EUR")


@pytest.mark.parametrize(
    "ligne",
    [
        "{json casse",
        '["pas", "un", "objet"]',
        '{"id": "TX-1", "compte": "FR-1", "montant": 10}',
        '{"id": "", "compte": "FR-1", "montant": 10, "devise": "EUR"}',
        '{"id": "TX-1", "compte": "FR-1", "montant": true, "devise": "EUR"}',
    ],
)
def test_parser_transaction_erreurs_format(ligne: str) -> None:
    with pytest.raises(ErreurFormatLigne):
        parser_transaction(ligne, numero_ligne=4)


@pytest.mark.parametrize(
    "ligne",
    [
        '{"id": "TX-1", "compte": "FR-1", "montant": 0, "devise": "EUR"}',
        '{"id": "TX-1", "compte": "FR-1", "montant": -5.5, "devise": "EUR"}',
        '{"id": "TX-1", "compte": "FR-1", "montant": 10.0, "devise": "JPY"}',
    ],
)
def test_parser_transaction_erreurs_metier(ligne: str) -> None:
    with pytest.raises(ErreurRegleMetier):
        parser_transaction(ligne, numero_ligne=7)


def test_valider_flux_et_agreger_jeu_essai() -> None:
    with (DATA_DIR / "transactions.jsonl").open("r", encoding="utf-8") as flux:
        rapport = valider_flux(flux)

    assert len(rapport.valides) == 4
    assert len(rapport.erreurs) == 4
    assert rapport.erreurs[0].startswith("Ligne 3:")
    assert rapport.erreurs[1].startswith("Ligne 4:")
    assert rapport.erreurs[2].startswith("Ligne 5:")
    assert rapport.erreurs[3].startswith("Ligne 7:")

    totaux = agreger_par_devise(rapport.valides)
    assert totaux == {"EUR": 200.0, "USD": 80.0, "GBP": 42.0}


def test_cli_main_succes(capsys: pytest.CaptureFixture[str]) -> None:
    code = main([str(DATA_DIR / "transactions.jsonl")])
    sortie = capsys.readouterr()

    assert code == 0
    assert "Valides: 4 | Erreurs: 4" in sortie.out
    assert "EUR: 200.00" in sortie.out
    assert "GBP: 42.00" in sortie.out
    assert "USD: 80.00" in sortie.out


def test_cli_main_fichier_absent(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    code = main([str(tmp_path / "absent.jsonl")])
    sortie = capsys.readouterr()

    assert code == 2
    assert sortie.err.strip() != ""
