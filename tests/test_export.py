import csv
import json

from gestion_notes.export import exporter_csv, exporter_json


def test_exporter_csv(tmp_path):
    lignes = [(1, "Abena", 15.5), (2, "Benoit", 9.0)]
    cible = tmp_path / "classement.csv"

    exporter_csv(lignes, cible)

    with cible.open("r", encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter=";"))

    assert rows[0] == ["rang", "nom", "moyenne", "mention"]
    assert rows[1] == ["1", "Abena", "15.50", "Bien"]
    assert rows[2] == ["2", "Benoit", "9.00", "Ajourné"]


def test_exporter_json(tmp_path):
    lignes = [(1, "Abena", 15.5), (2, "Benoit", 9.0)]
    cible = tmp_path / "classement.json"

    exporter_json(lignes, cible)

    contenu = json.loads(cible.read_text(encoding="utf-8"))
    assert isinstance(contenu, list)
    assert len(contenu) == 2
    assert contenu[0] == {
        "rang": 1,
        "nom": "Abena",
        "moyenne": 15.5,
        "mention": "Bien",
    }
    assert isinstance(contenu[0]["moyenne"], float)
    assert contenu[1] == {
        "rang": 2,
        "nom": "Benoit",
        "moyenne": 9.0,
        "mention": "Ajourné",
    }
