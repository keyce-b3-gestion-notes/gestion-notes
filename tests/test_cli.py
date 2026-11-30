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
