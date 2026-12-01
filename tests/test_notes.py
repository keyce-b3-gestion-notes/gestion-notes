import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_moyenne_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_moyenne_ponderee():
    assert moyenne([10, 16], [1, 2]) == 14


def test_moyenne_ponderee_cas_limites():
    assert moyenne([10, 16], [0, 2]) == 16
    assert moyenne([10, 15], [0.5, 1.5]) == 13.75


def test_moyenne_ponderee_erreurs():
    with pytest.raises(ValueError):
        moyenne([], [])
    with pytest.raises(ValueError):
        moyenne([10, 12], [1])
    with pytest.raises(ValueError):
        moyenne([10, 12], [1, -1])
    with pytest.raises(ValueError):
        moyenne([10, 12], [0, 0])


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"
    assert mention(17.99) == "Très bien"
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"


def test_admis():
    assert admis(10)
    assert not admis(9.99)
