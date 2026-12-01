"""Statistiques simples sur une liste de notes."""
from .notes import admis, moyenne


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def statistiques(moyennes):
    """Calcule moyenne, médiane, écart et taux de réussite d'une liste de moyennes."""
    if not moyennes:
        return None
    nb_admis = 0
    for m in moyennes:
        if admis(m):
            nb_admis += 1
    taux = round((nb_admis / len(moyennes)) * 100, 1)
    return {
        "moyenne": moyenne(moyennes),
        "mediane": round(mediane(moyennes), 2),
        "ecart": round(ecart(moyennes), 2),
        "taux_reussite": taux,
    }
