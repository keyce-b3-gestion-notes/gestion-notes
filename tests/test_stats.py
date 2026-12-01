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


def test_statistiques_tous_admis():
    res = statistiques([10, 12, 15])
    assert res == {
        "moyenne": 12.33,
        "mediane": 12,
        "ecart": 5,
        "taux_reussite": 100.0,
    }


def test_statistiques_aucun_admis():
    res = statistiques([5, 8, 9.99])
    assert res is not None
    assert res["taux_reussite"] == 0.0


def test_statistiques_un_seul_etudiant():
    res = statistiques([14])
    assert res == {
        "moyenne": 14,
        "mediane": 14,
        "ecart": 0,
        "taux_reussite": 100.0,
    }


def test_statistiques_notes_identiques():
    res = statistiques([12, 12, 12])
    assert res == {
        "moyenne": 12.0,
        "mediane": 12,
        "ecart": 0,
        "taux_reussite": 100.0,
    }
