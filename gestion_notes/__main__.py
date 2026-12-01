"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""

import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import statistiques


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="gestion_notes",
        description="Classement d'une promotion",
    )
    parser.add_argument(
        "fichier",
        help="Fichier CSV de notes (nom;note1;note2;...)",
    )
    parser.add_argument(
        "--export",
        metavar="FICHIER",
        help="Exporter le classement en CSV",
    )
    parser.add_argument(
        "--json",
        dest="export_json",
        metavar="FICHIER",
        help="Exporter le classement en JSON",
    )
    parser.add_argument(
        "--tri", choices=["nom", "moyenne"], default="moyenne"
    )
    args = parser.parse_args(argv)

    etudiants = lire_csv(args.fichier)
    etudiants_valides = {}
    for nom, notes in etudiants.items():
        if not notes:
            print(f"Avertissement : {nom} n'a aucune note.", file=sys.stderr)
            continue
        etudiants_valides[nom] = notes

    lignes = classer(etudiants_valides)
    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1].casefold())
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>2} {nom:<12} {moy:.2f} {mention(moy)} {statut}")

    moyennes = [moy for _, _, moy in lignes]
    res = statistiques(moyennes)
    if res is None:
        print("Promotion vide : aucune statistique disponible.")
    else:
        print(
            f"Moyenne : {res['moyenne']:.2f} | "
            f"Médiane : {res['mediane']:.2f} | "
            f"Écart : {res['ecart']:.2f} | "
            f"Admis : {res['taux_reussite']:.1f}%"
        )

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")


    if args.export_json:
        exporter_json(lignes, args.export_json)
        print(f"Classement exporté en JSON dans {args.export_json}")


if __name__ == "__main__":
    main()
