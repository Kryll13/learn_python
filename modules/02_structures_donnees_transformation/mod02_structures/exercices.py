"""Exercices du Module 02 : dataclasses, compréhensions, CSV et JSON."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Commande:
    """Représentation immuable d'une commande client."""

    identifiant: str
    client: str
    ville: str
    categorie: str
    montant_ht: float
    taux_tva: float
    statut: str

    @property
    def montant_ttc(self) -> float:
        """Calcule le montant TTC arrondi à 2 décimales : ``montant_ht * (1 + taux_tva)``."""
        raise NotImplementedError("À implémenter dans le Module 02.")


def charger_commandes(chemin_csv: Path) -> list[Commande]:
    """Charge la liste des commandes depuis un fichier CSV UTF-8.

    Args:
        chemin_csv: Chemin vers le fichier CSV (séparateur ``,`` avec en-tête).

    Returns:
        Liste des objets ``Commande``.

    Raises:
        FileNotFoundError: Si le fichier CSV n'existe pas.
    """
    raise NotImplementedError("À implémenter dans le Module 02.")


def charger_remises(chemin_json: Path) -> dict[str, float]:
    """Charge la table des remises par catégorie depuis un fichier JSON UTF-8."""
    raise NotImplementedError("À implémenter dans le Module 02.")


def filtrer_commandes_payees(commandes: list[Commande]) -> list[Commande]:
    """Retourne uniquement les commandes dont ``statut == "payee"``."""
    raise NotImplementedError("À implémenter dans le Module 02.")


def total_ttc_par_categorie(commandes: list[Commande]) -> dict[str, float]:
    """Agrège le montant TTC total par catégorie (arrondi à 2 décimales)."""
    raise NotImplementedError("À implémenter dans le Module 02.")


def total_ttc_avec_remises(
    commandes: list[Commande],
    remises_par_categorie: dict[str, float],
) -> float:
    """Calcule le total TTC après application des remises par catégorie.

    Une remise de ``0.10`` applique un facteur ``(1 - 0.10)``.
    Si une catégorie n'est pas dans ``remises_par_categorie``, sa remise vaut ``0.0``.
    Le total retourné est arrondi à 2 décimales.
    """
    raise NotImplementedError("À implémenter dans le Module 02.")


def top_clients(commandes: list[Commande], limite: int = 3) -> list[tuple[str, float]]:
    """Retourne les ``limite`` meilleurs clients par total TTC décroissant.

    En cas d'égalité de montant TTC, les clients sont triés par ordre alphabétique
    croissant sur leur nom. Chaque montant est arrondi à 2 décimales.
    """
    raise NotImplementedError("À implémenter dans le Module 02.")


def exporter_rapport_json(commandes: list[Commande], chemin_sortie: Path) -> None:
    """Exporte un rapport synthétique JSON UTF-8 (``ensure_ascii=False``).

    Structure attendue :
    ```json
    {
      "nombre_commandes": 6,
      "total_ttc": 1080.0,
      "par_categorie": {
        "Logiciel": 600.0,
        "Matériel": 420.0,
        "Périphérique": 60.0
      }
    }
    ```
    """
    raise NotImplementedError("À implémenter dans le Module 02.")
