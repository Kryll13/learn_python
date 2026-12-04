"""Exercices du Module 04 : Protocol, dépôts interchangeables et service métier."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Protocol

StatutTache = Literal["a_faire", "en_cours", "terminee"]


class ErreurTacheIntrouvable(KeyError):
    """Levée lorsqu'un identifiant de tâche est absent du dépôt."""


class ErreurTacheExistante(ValueError):
    """Levée lorsqu'on tente d'ajouter une tâche avec un identifiant déjà pris."""


class ErreurPrioriteInvalide(ValueError):
    """Levée lorsque la priorité d'une tâche n'est pas comprise entre 1 et 3."""


@dataclass
class Tache:
    """Entité représentant une tâche technique."""

    identifiant: str
    titre: str
    priorite: int
    statut: StatutTache = "a_faire"
    tags: list[str] = field(default_factory=list)


class DepotTaches(Protocol):
    """Contrat structurel (Protocol) pour la persistance des tâches."""

    def charger(self) -> list[Tache]:
        """Charge toutes les tâches stockées."""
        ...

    def sauvegarder(self, taches: list[Tache]) -> None:
        """Persiste la liste complète des tâches."""
        ...


class DepotMemoire:
    """Implémentation en mémoire vive d'un dépôt de tâches (pour tests rapides)."""

    def __init__(self, initial: list[Tache] | None = None) -> None:
        """Initialise le dépôt avec une copie optionnelle de tâches initiales."""
        raise NotImplementedError("À implémenter dans le Module 04.")

    def charger(self) -> list[Tache]:
        """Retourne une copie de la liste des tâches en mémoire."""
        raise NotImplementedError("À implémenter dans le Module 04.")

    def sauvegarder(self, taches: list[Tache]) -> None:
        """Remplace le contenu en mémoire par une copie de ``taches``."""
        raise NotImplementedError("À implémenter dans le Module 04.")


class DepotJson:
    """Implémentation persistante d'un dépôt de tâches dans un fichier JSON UTF-8."""

    def __init__(self, chemin: Path) -> None:
        """Associe le dépôt à un fichier JSON sur disque."""
        self.chemin = chemin

    def charger(self) -> list[Tache]:
        """Charge les tâches depuis ``self.chemin``, ou retourne ``[]`` s'il n'existe pas."""
        raise NotImplementedError("À implémenter dans le Module 04.")

    def sauvegarder(self, taches: list[Tache]) -> None:
        """Écrit les tâches en JSON UTF-8 (``ensure_ascii=False``, ``indent=2``)."""
        raise NotImplementedError("À implémenter dans le Module 04.")


class ServiceTaches:
    """Logique métier découplée du stockage via le protocole ``DepotTaches``."""

    def __init__(self, depot: DepotTaches) -> None:
        """Injecte le dépôt conforme au protocole ``DepotTaches``."""
        self._depot = depot

    def ajouter(self, tache: Tache) -> None:
        """Valide et ajoute une nouvelle tâche puis persiste la liste.

        Raises:
            ErreurPrioriteInvalide: Si ``priorite`` n'est pas dans ``{1, 2, 3}``.
            ErreurTacheExistante: Si ``identifiant`` existe déjà.
        """
        raise NotImplementedError("À implémenter dans le Module 04.")

    def terminer(self, identifiant: str) -> Tache:
        """Passe le statut de la tâche ciblée à ``"terminee"`` et sauvegarde.

        Raises:
            ErreurTacheIntrouvable: Si aucune tâche ne correspond à ``identifiant``.
        """
        raise NotImplementedError("À implémenter dans le Module 04.")

    def lister(self, statut: StatutTache | None = None) -> list[Tache]:
        """Liste les tâches (filtrées éventuellement par ``statut``).

        Tri déterministe : ``priorite`` croissante, puis ``identifiant`` croissant.
        """
        raise NotImplementedError("À implémenter dans le Module 04.")

    def compter_par_statut(self) -> dict[str, int]:
        """Retourne le décompte des tâches pour chaque statut présent."""
        raise NotImplementedError("À implémenter dans le Module 04.")
