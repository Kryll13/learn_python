"""Exercices du Module 03 : validation de flux JSONL, exceptions métier et CLI."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

DEVISES_AUTORISEES: frozenset[str] = frozenset({"EUR", "USD", "GBP"})


class ErreurTransaction(ValueError):
    """Exception de base pour les erreurs de validation de transaction."""


class ErreurFormatLigne(ErreurTransaction):
    """Levée lorsque la syntaxe JSON ou la structure des champs est invalide."""


class ErreurRegleMetier(ErreurTransaction):
    """Levée lorsqu'une règle métier (montant > 0, devise autorisée) échoue."""


@dataclass(frozen=True)
class Transaction:
    """Transaction financière validée."""

    identifiant: str
    compte: str
    montant: float
    devise: str


@dataclass(frozen=True)
class RapportFlux:
    """Résultat de validation d'un flux de lignes JSONL."""

    valides: list[Transaction]
    erreurs: list[str]


def parser_transaction(ligne: str, numero_ligne: int) -> Transaction:
    """Parse et valide une ligne JSONL représentant une transaction.

    Règles de format (``ErreurFormatLigne``) :
    - La ligne doit être un objet JSON valide.
    - Les clés ``"id"``, ``"compte"``, ``"montant"`` et ``"devise"`` sont obligatoires.
    - ``id``, ``compte`` et ``devise`` doivent être des chaînes non vides.
    - ``montant`` doit être un nombre (``int`` ou ``float``, pas ``bool``).

    Règles métier (``ErreurRegleMetier``) :
    - ``montant`` doit être strictement supérieur à ``0``.
    - ``devise`` (normalisée en majuscules) doit appartenir à ``DEVISES_AUTORISEES``.

    Args:
        ligne: Contenu brut de la ligne.
        numero_ligne: Numéro de ligne (base 1) pour contextualiser les messages d'erreur.

    Returns:
        Une instance validée de ``Transaction``.
    """
    raise NotImplementedError("À implémenter dans le Module 03.")


def valider_flux(lignes: Iterable[str]) -> RapportFlux:
    """Valide un flux itérable de lignes JSONL sans interrompre le traitement sur erreur.

    Les lignes vides (ou composées uniquement d'espaces) sont ignorées.
    Chaque erreur capturée est formatée sous la forme ``"Ligne {numero}: {message}"``.
    """
    raise NotImplementedError("À implémenter dans le Module 03.")


def agreger_par_devise(transactions: Iterable[Transaction]) -> dict[str, float]:
    """Additionne les montants des transactions par devise (arrondi à 2 décimales)."""
    raise NotImplementedError("À implémenter dans le Module 03.")


def main(argv: list[str] | None = None) -> int:
    """Point d'entrée CLI prenant un chemin de fichier JSONL en argument positionnel.

    Comportement attendu :
    - Si le fichier n'existe pas, écrit un message explicite sur ``sys.stderr`` et
      retourne ``2``.
    - Sinon, valide le flux, affiche sur ``stdout`` une ligne de résumé au format
      ``"Valides: {nb_valides} | Erreurs: {nb_erreurs}"`` suivie d'une ligne par
      devise triée alphabétiquement (ex. ``"EUR: 200.00"``), puis retourne ``0``.
    """
    raise NotImplementedError("À implémenter dans le Module 03.")


if __name__ == "__main__":
    raise SystemExit(main())
