# Guide de contribution

## 1. Présentation

Projet Gestion des notes — KEYCE Bachelor 3.
TP final Git et GitHub — Groupe 10.

## 2. Organisation des branches

- main : versions stables et validées.
- develop : intégration des contributions.
- feature/* : nouvelles fonctionnalités.
- fix/* : corrections de bugs.
- release/* : preparation des versions stables.
- hotfix/* : corrections urgentes des versions publiees.

Chaque membre travaille sur une branche dédiée.
Les modifications directes sur main et develop sont interdites
par convention de travail.

## 3. Préparation de l'environnement

Python 3.10 ou supérieur est nécessaire.

    python -m venv .venv

Activation sous Windows avec Git Bash :

    source .venv/Scripts/activate

Activation sous Linux ou macOS :

    source .venv/bin/activate

Installation des dépendances :

    python -m pip install -e ".[dev]"

## 4. Création d'une branche

    git switch develop
    git pull --ff-only origin develop
    git switch -c feature/numero-description

Utiliser fix/numero-description pour un bug.

## 5. Convention des messages de commit

Respecter la convention Conventional Commits :

    type(scope): description concise

Le scope est facultatif. Le marqueur ! peut signaler une modification incompatible.

Types autorisés par convention d'équipe :

- feat : nouvelle fonctionnalité.
- fix : correction de bug.
- docs : documentation.
- style : présentation du code.
- refactor : restructuration du code.
- test : ajout ou modification de tests.
- chore : maintenance du projet.
- ci : intégration continue.
- build : construction du projet.
- perf : amélioration des performances.

Exemples :

    feat: ajouter la moyenne ponderee
    fix: corriger le classement ex aequo
    docs: completer le guide utilisateur
    ci: configurer les tests automatiques

Les commits doivent être atomiques, explicites
et associés au travail réellement effectué.

## 6. Activation des hooks Git

Les hooks partagés sont disponibles dans .githooks.

Pour les activer :

    git config --local core.hooksPath .githooks

Vérifier leur configuration :

    git config --get core.hooksPath

Sous Linux et macOS, vérifier également que
les scripts des hooks sont exécutables.

Ne pas contourner les hooks pour masquer une erreur.

## 7. Vérifications avant publication

    python -m pytest
    python -m ruff check .
    python -m build
    git diff --check
    git status

Les anomalies doivent être corrigées ou signalées
dans la pull request si elles préexistent au travail.

## 8. Publication de la branche

    git push -u origin NOM_DE_LA_BRANCHE

Créer une pull request vers develop.

## 9. Règles de revue

Chaque pull request doit :

- référencer l'issue correspondante ;
- décrire clairement les modifications ;
- présenter les vérifications effectuées ;
- signaler les difficultés et limites ;
- être examinée par un autre membre ;
- résoudre les commentaires de revue ;
- satisfaire les contrôles CI applicables.

Un auteur ne valide pas sa propre pull request.

La fusion vers main est réservée aux versions
collectives validées.

## 10. Gestion des versions

Les versions suivent le versionnage sémantique :

    MAJEURE.MINEURE.CORRECTIF

Les livraisons obligatoires sont :

- v1.0.0 : premiere version stable.
- v1.0.1 : version corrective.

La version declaree dans pyproject.toml doit correspondre a celle de gestion_notes/__init__.py.

Les versions stables sont marquees par des tags sur main apres revue et validation CI.

Les corrections de production sont reintegrees dans develop par pull request.

## 11. Responsabilité collective

Chaque membre utilise son propre compte GitHub.

Verifier son identite avant de contribuer :

    git config user.name
    git config user.email

En cas de travail conjoint, utiliser une attribution Co-authored-by correspondant aux contributions reelles.
Les contributions et validations doivent être réelles.
Aucun résultat de test ne doit être inventé.


## Exception applicable aux commits de fusion

Les commits ordinaires doivent respecter la convention Conventional Commits.

Les commits de fusion possédant exactement deux parents peuvent également utiliser le format standard `Merge pull request #numero from auteur/branche`.

Le vérificateur CI contrôle la structure réelle du commit. Un commit ordinaire imitant un message de fusion est rejeté.

Cette exception ne désactive aucun contrôle d'intégration continue.
