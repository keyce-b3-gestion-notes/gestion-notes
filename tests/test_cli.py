import pytest

from gestion_notes.__main__ import main


@pytest.fixture
def fichier_notes(tmp_path):
    csv_path = tmp_path / "promo.csv"
    csv_path.write_text(
        "Zoe;17;19\nMoussa;15;17\nAbena;10;12\n",
        encoding="utf-8",
    )
    return str(csv_path)


def test_cli_tri_par_defaut_moyenne(fichier_notes, capsys):
    main([fichier_notes])
    lignes = capsys.readouterr().out.strip().splitlines()
    noms = [ligne.split()[1] for ligne in lignes]
    rangs = [int(ligne.split()[0]) for ligne in lignes]

    assert noms == ["Zoe", "Moussa", "Abena"]
    assert rangs == [1, 2, 3]


def test_cli_tri_par_nom_conserve_rangs_merite(fichier_notes, capsys):
    main([fichier_notes, "--tri", "nom"])
    lignes = capsys.readouterr().out.strip().splitlines()
    noms = [ligne.split()[1] for ligne in lignes]
    rangs = [int(ligne.split()[0]) for ligne in lignes]

    assert noms == ["Abena", "Moussa", "Zoe"]
    assert rangs == [3, 2, 1]


def test_cli_tri_choix_invalide(fichier_notes):
    with pytest.raises(SystemExit):
        main([fichier_notes, "--tri", "age"])
