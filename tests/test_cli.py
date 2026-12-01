import json

import pytest

from gestion_notes.__main__ import main


def test_cli_statistiques(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Alice;12;14\nBob;8;8\n", encoding="utf-8")

    main([str(fichier)])
    sortie = capsys.readouterr().out

    assert "Moyenne : 10.50" in sortie
    assert "Médiane : 10.50" in sortie
    assert "Écart : 5.00" in sortie
    assert "Admis : 50.0%" in sortie


def test_cli_promotion_vide(tmp_path, capsys):
    fichier = tmp_path / "vide.csv"
    fichier.write_text("", encoding="utf-8")

    main([str(fichier)])
    sortie = capsys.readouterr().out

    assert "Promotion vide" in sortie


def test_cli_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])
    captured = capsys.readouterr()

    assert "Gaston" in captured.err
    assert "Abena" in captured.out
    assert "13.00" in captured.out


def test_cli_statut_admission(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nBenoit;6;8\n", encoding="utf-8")

    main([str(fichier)])
    captured = capsys.readouterr()

    assert "Abena" in captured.out
    assert "Admis" in captured.out
    assert "Benoit" in captured.out
    assert "Ajourné" in captured.out


def test_cli_export_json(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    sortie_json = tmp_path / "classement.json"
    fichier.write_text("Abena;12;14\nBenoit;8;10\n", encoding="utf-8")

    main([str(fichier), "--json", str(sortie_json)])
    captured = capsys.readouterr()

    assert sortie_json.exists()
    assert str(sortie_json) in captured.out
    data = json.loads(sortie_json.read_text(encoding="utf-8"))
    assert data[0]["nom"] == "Abena"
    assert data[0]["moyenne"] == 13.0
    assert data[1]["nom"] == "Benoit"
    assert data[1]["moyenne"] == 9.0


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
    lignes = [
        ligne
        for ligne in capsys.readouterr().out.splitlines()
        if ligne.split() and ligne.split()[0].isdigit()
    ]
    noms = [ligne.split()[1] for ligne in lignes]
    rangs = [int(ligne.split()[0]) for ligne in lignes]

    assert noms == ["Zoe", "Moussa", "Abena"]
    assert rangs == [1, 2, 3]


def test_cli_tri_par_nom_conserve_rangs_merite(fichier_notes, capsys):
    main([fichier_notes, "--tri", "nom"])
    lignes = [
        ligne
        for ligne in capsys.readouterr().out.splitlines()
        if ligne.split() and ligne.split()[0].isdigit()
    ]
    noms = [ligne.split()[1] for ligne in lignes]
    rangs = [int(ligne.split()[0]) for ligne in lignes]

    assert noms == ["Abena", "Moussa", "Zoe"]
    assert rangs == [3, 2, 1]


def test_cli_tri_choix_invalide(fichier_notes):
    with pytest.raises(SystemExit):
        main([fichier_notes, "--tri", "age"])
