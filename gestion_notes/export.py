import csv
import json
from pathlib import Path

from .notes import mention


def exporter_csv(lignes, chemin):
    path = Path(chemin)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["rang", "nom", "moyenne", "mention"])
        for rang, nom, moy in lignes:
            writer.writerow([rang, nom, f"{moy:.2f}", mention(moy)])


def exporter_json(lignes, chemin):
    path = Path(chemin)
    donnees = [
        {
            "rang": rang,
            "nom": nom,
            "moyenne": round(float(moy), 2),
            "mention": mention(moy),
        }
        for rang, nom, moy in lignes
    ]
    path.write_text(
        json.dumps(donnees, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
