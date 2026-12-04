"""Fonctions de diagnostic de l'environnement isolé uv, de Git global et de GitHub SSH."""

from __future__ import annotations

import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RuntimeInfo:
    """Informations sur l'interpréteur Python actif."""

    python_version: tuple[int, int, int]
    executable: Path
    prefix: Path
    base_prefix: Path
    is_venv: bool


def is_isolated_venv() -> bool:
    """Indique si Python s'exécute dans un environnement virtuel isolé."""
    return Path(sys.prefix).resolve() != Path(sys.base_prefix).resolve()


def get_runtime_info() -> RuntimeInfo:
    """Retourne les métadonnées de l'interpréteur Python courant."""
    major, minor, micro = sys.version_info[:3]
    prefix = Path(sys.prefix).resolve()
    base_prefix = Path(sys.base_prefix).resolve()
    return RuntimeInfo(
        python_version=(major, minor, micro),
        executable=Path(sys.executable),
        prefix=prefix,
        base_prefix=base_prefix,
        is_venv=prefix != base_prefix,
    )


def validate_global_git_config(entries: Iterable[tuple[str, str]]) -> dict[str, str]:
    """Normalise et valide les paramètres essentiels de ``git config --global``.

    Args:
        entries: Paires ``(cle, valeur)`` issues d'une configuration Git globale.

    Returns:
        Dictionnaire ``{cle_normalisee: valeur_nettoyee}``.

    Raises:
        ValueError: Si une clé est vide ou si ``user.name`` / ``user.email`` manque.
    """
    config: dict[str, str] = {}
    for raw_key, raw_value in entries:
        key = raw_key.strip().lower()
        if not key:
            raise ValueError("Une clé de configuration Git ne peut pas être vide.")
        config[key] = raw_value.strip()

    for required_key in ("user.name", "user.email"):
        if not config.get(required_key):
            raise ValueError(f"Paramètre Git global obligatoire manquant ou vide : {required_key}")

    return config


def parse_github_ssh_config(config_text: str) -> dict[str, str]:
    """Extrait les directives du bloc ``Host github.com`` d'un fichier ``~/.ssh/config``.

    Args:
        config_text: Contenu brut d'une configuration OpenSSH.

    Returns:
        Dictionnaire des directives du bloc ``github.com`` (clés en minuscules),
        ou dictionnaire vide si aucun bloc ``github.com`` n'est présent.
    """
    github_directives: dict[str, str] = {}
    in_github_block = False

    for raw_line in config_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        parts = line.split(maxsplit=1)
        if len(parts) < 2:
            continue

        directive = parts[0].lower()
        argument = parts[1].strip()

        if directive == "host":
            aliases = argument.split()
            in_github_block = "github.com" in aliases
        elif in_github_block:
            github_directives[directive] = argument

    return github_directives


def build_github_ssh_remote(utilisateur: str, depot: str) -> str:
    """Construit l'URL SSH canonique d'un dépôt GitHub.

    Exemple : ``git@github.com:alice/learn_python2.git``.
    """
    user_clean = utilisateur.strip()
    repo_clean = depot.strip()

    if repo_clean.endswith(".git"):
        repo_clean = repo_clean[:-4]

    if not user_clean or any(ch.isspace() or ch == "/" for ch in user_clean):
        raise ValueError(f"Nom d'utilisateur GitHub invalide : {utilisateur!r}")
    if not repo_clean or any(ch.isspace() or ch == "/" for ch in repo_clean):
        raise ValueError(f"Nom de dépôt GitHub invalide : {depot!r}")

    return f"git@github.com:{user_clean}/{repo_clean}.git"
