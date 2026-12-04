"""Exercices du Module 01 : pathlib, encodage UTF-8, typage et parsing texte."""

from __future__ import annotations

from pathlib import Path
from typing import TypedDict


class ArticleInventaire(TypedDict):
    """Représentation typée d'une ligne d'inventaire."""

    nom: str
    quantite: int
    prix_unitaire: float


def normaliser_chemin(brut: str) -> Path:
    """Nettoie une chaîne de chemin (Windows ou POSIX) et retourne un ``Path``.

    Args:
        brut: Chemin brut pouvant contenir des espaces de bord ou des ``\\``.

    Returns:
        Un objet ``pathlib.Path`` non vide.

    Raises:
        ValueError: Si la chaîne nettoyée est vide.
    """
    raise NotImplementedError("À implémenter dans le Module 01.")


def charger_inventaire(chemin: Path) -> list[ArticleInventaire]:
    """Charge un fichier texte d'inventaire encodé en UTF-8.

    Format attendu par ligne utile : ``nom;quantite;prix_unitaire``.
    Les lignes vides et les lignes commençant par ``#`` sont ignorées.
    Les espaces autour de chaque champ sont supprimés.

    Args:
        chemin: Chemin du fichier d'inventaire.

    Returns:
        Liste ordonnée des articles chargés.

    Raises:
        FileNotFoundError: Si ``chemin`` n'existe pas.
        ValueError: Si une ligne utile n'a pas exactement 3 champs valides ou si
            ``quantite < 0`` ou ``prix_unitaire < 0``.
    """
    raise NotImplementedError("À implémenter dans le Module 01.")


def calculer_valeur_stock(articles: list[ArticleInventaire]) -> float:
    """Calcule la valeur totale du stock arrondie à 2 décimales.

    Args:
        articles: Liste d'articles typés ``ArticleInventaire``.

    Returns:
        Somme des ``quantite * prix_unitaire`` arrondie à 2 décimales.
    """
    raise NotImplementedError("À implémenter dans le Module 01.")


def compter_niveaux_logs(chemin: Path) -> dict[str, int]:
    """Compte le nombre d'occurrences de chaque niveau dans un journal texte UTF-8.

    Chaque ligne non vide suit le format ``[AAAA-MM-JJ HH:MM:SS] NIVEAU message...``.

    Args:
        chemin: Chemin vers le fichier de journal.

    Returns:
        Dictionnaire ``{niveau: nombre_occurrences}`` (ex. ``{"INFO": 3, "WARN": 2}``).

    Raises:
        FileNotFoundError: Si ``chemin`` n'existe pas.
        ValueError: Si une ligne non vide ne respecte pas le format attendu.
    """
    raise NotImplementedError("À implémenter dans le Module 01.")
