## Exception applicable aux commits de fusion

Les commits ordinaires doivent respecter la convention Conventional Commits.

Les commits de fusion possédant exactement deux parents peuvent également utiliser le format standard `Merge pull request #numero from auteur/branche`.

Le vérificateur CI contrôle la structure réelle du commit. Un commit ordinaire imitant un message de fusion est rejeté.

Cette exception ne désactive aucun contrôle d'intégration continue.