import json

from gestion_notes.__main__ import main


def test_cli_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])
    captured = capsys.readouterr()

    assert "Gaston" in captured.err
    assert "Abena" in captured.out
    assert "13.00" in captured.out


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
