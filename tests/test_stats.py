from gestion_notes.stats import ecart, mediane, statistiques


def test_ecart():
    assert ecart([8, 12, 17]) == 9


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11


def test_statistiques():
    res = statistiques([8, 10, 14, 16])
    assert res == {
        "moyenne": 12.0,
        "mediane": 12.0,
        "ecart": 8,
        "taux_reussite": 75.0,
    }


def test_statistiques_vide():
    assert statistiques([]) is None
