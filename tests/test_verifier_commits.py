
"""Tests du controle des messages de commit."""

import pytest

from outils.verifier_commits import valid_subject


@pytest.mark.parametrize(
    "subject, parents, expected",
    [
        ("feat: ajouter une fonctionnalite", ("a",), True),
        ("fix(notes): corriger la moyenne", ("a",), True),
        ("docs: actualiser le guide", ("a",), True),
        ("ci: configurer les tests", ("a",), True),
        ("feat!: modifier API", ("a",), True),
        ("fix(notes)!: modifier API", ("a",), True),
        ("Modification du programme", ("a",), False),
        ("fix:", ("a",), False),
        ("fix: ", ("a",), False),
        ("inconnu: modification", ("a",), False),
        (
            "Merge pull request #19 from auteur/branche",
            ("a", "b"),
            True,
        ),
        (
            "Merge pull request #19 from auteur/branche",
            ("a",),
            False,
        ),
        ("Fusion non conventionnelle", ("a", "b"), False),
        ("Merge pull request #0 from auteur/branche", ("a", "b"), False),
        ("chore: integrer les contributions", ("a", "b"), True),
    ],
)
def test_valid_subject(subject, parents, expected):
    assert valid_subject(subject, parents) is expected
