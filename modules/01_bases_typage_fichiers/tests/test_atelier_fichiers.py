"""Tests unitaires servant de spécification pour le Module 01."""

from __future__ import annotations

from pathlib import Path

import pytest

from mod01_fichiers.exercices import (
    ArticleInventaire,
    calculer_valeur_stock,
    charger_inventaire,
    compter_niveaux_logs,
    normaliser_chemin,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def test_normaliser_chemin_accepte_windows_et_posix() -> None:
    chemin = normaliser_chemin(r"  modules\01_bases_typage_fichiers\data\inventaire_brut.txt  ")
    assert isinstance(chemin, Path)
    assert chemin.name == "inventaire_brut.txt"
    assert chemin.parts[-2:] == ("data", "inventaire_brut.txt")


def test_normaliser_chemin_rejette_chaine_vide() -> None:
    with pytest.raises(ValueError):
        normaliser_chemin("   ")


def test_charger_inventaire_jeu_essai() -> None:
    articles = charger_inventaire(DATA_DIR / "inventaire_brut.txt")

    assert len(articles) == 5
    assert articles[0] == ArticleInventaire(
        nom="Clé USB 64 Go",
        quantite=12,
        prix_unitaire=14.5,
    )
    assert articles[1]["nom"] == "Écran 27 pouces IPS"
    assert articles[2]["nom"] == "Câble réseau Cat6 (5m)"
    assert articles[2]["quantite"] == 25
    assert articles[4]["quantite"] == 0


def test_charger_inventaire_fichier_absent(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        charger_inventaire(tmp_path / "inexistant.txt")


def test_charger_inventaire_ligne_invalide(tmp_path: Path) -> None:
    fichier = tmp_path / "casse.txt"
    fichier.write_text("Clé USB;-3;10.0\n", encoding="utf-8")

    with pytest.raises(ValueError):
        charger_inventaire(fichier)


def test_calculer_valeur_stock() -> None:
    articles = charger_inventaire(DATA_DIR / "inventaire_brut.txt")
    # 12*14.5 + 4*229.90 + 25*7.20 + 7*49.95 + 0*12.0 = 174.0 + 919.6 + 180.0 + 349.65 = 1623.25
    assert calculer_valeur_stock(articles) == 1623.25
    assert calculer_valeur_stock([]) == 0.0


def test_compter_niveaux_logs_jeu_essai() -> None:
    compteurs = compter_niveaux_logs(DATA_DIR / "journal_evenements.txt")
    assert compteurs == {"INFO": 3, "WARN": 2, "ERROR": 2}


def test_compter_niveaux_logs_ligne_malformee(tmp_path: Path) -> None:
    fichier = tmp_path / "bad.log"
    fichier.write_text("Ligne sans horodatage\n", encoding="utf-8")

    with pytest.raises(ValueError):
        compter_niveaux_logs(fichier)
