"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Moyenne arithmétique ou pondérée d'une liste de notes sur 20."""
    if not notes:
        raise ValueError("La liste de notes ne peut pas être vide")
    if coefficients is None:
        return round(sum(notes) / len(notes), 2)
    if len(notes) != len(coefficients):
        raise ValueError("Les notes et les coefficients doivent avoir la même longueur")
    total_coeff = sum(coefficients)
    if any(c < 0 for c in coefficients) or total_coeff <= 0:
        raise ValueError("Les coefficients doivent être positifs ou nuls et de somme positive")
    total = 0
    for i in range(len(notes)):
        total += notes[i] * coefficients[i]
    return round(total / total_coeff, 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m < 18:
        return "Très bien"
    return "Excellent"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10
