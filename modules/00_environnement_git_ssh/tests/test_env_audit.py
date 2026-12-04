"""Tests de validation du Module 00 (uv, Git global et GitHub SSH)."""

from __future__ import annotations

from pathlib import Path

import pytest

from mod00_env.env_audit import (
    build_github_ssh_remote,
    get_runtime_info,
    is_isolated_venv,
    parse_github_ssh_config,
    validate_global_git_config,
)

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_runtime_is_isolated_python_312_plus() -> None:
    info = get_runtime_info()
    assert info.python_version >= (3, 12, 0)
    assert info.is_venv is True
    assert is_isolated_venv() is True
    assert info.prefix != info.base_prefix


def test_repository_hygiene_files_present() -> None:
    for filename in (".gitignore", ".gitattributes", "pyproject.toml", "README.md"):
        assert (REPO_ROOT / filename).is_file(), f"Fichier manquant : {filename}"

    gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    assert ".venv/" in gitignore


def test_validate_global_git_config_accepte_identite_valide() -> None:
    entries = [
        ("user.name", "  Alice Martin  "),
        ("user.email", "alice@exemple.fr"),
        ("init.defaultBranch", "main"),
        ("core.autocrlf", "true"),
    ]

    config = validate_global_git_config(entries)

    assert config["user.name"] == "Alice Martin"
    assert config["user.email"] == "alice@exemple.fr"
    assert config["init.defaultbranch"] == "main"


def test_validate_global_git_config_rejette_email_manquant() -> None:
    with pytest.raises(ValueError, match=r"user\.email"):
        validate_global_git_config([("user.name", "Alice Martin")])


def test_parse_github_ssh_config() -> None:
    sample_config = """
    # Configuration SSH pour GitHub
    Host github.com
        HostName github.com
        User git
        IdentityFile ~/.ssh/id_ed25519
        IdentitiesOnly yes

    Host autre-serveur
        HostName example.org
        User deploy
    """

    parsed = parse_github_ssh_config(sample_config)

    assert parsed == {
        "hostname": "github.com",
        "user": "git",
        "identityfile": "~/.ssh/id_ed25519",
        "identitiesonly": "yes",
    }


def test_build_github_ssh_remote() -> None:
    assert (
        build_github_ssh_remote("alice", "learn_python2")
        == "git@github.com:alice/learn_python2.git"
    )
    assert (
        build_github_ssh_remote("alice", "learn_python2.git")
        == "git@github.com:alice/learn_python2.git"
    )


@pytest.mark.parametrize(
    ("utilisateur", "depot"),
    [
        ("", "repo"),
        ("alice/dupont", "repo"),
        ("alice", "mon repo"),
    ],
)
def test_build_github_ssh_remote_rejette_entrees_invalides(
    utilisateur: str,
    depot: str,
) -> None:
    with pytest.raises(ValueError):
        build_github_ssh_remote(utilisateur, depot)
