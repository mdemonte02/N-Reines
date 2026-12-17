# Problème des n reines

Premier livrable du cours de mathématiques appliquées à l'informatique.

## Objectif

Placer n reines sur un échiquier de n × n cases sans qu'elles puissent s'attaquer.

Le projet est réalisé en Python avec PySAT pour la résolution et Tkinter pour l'affichage.

## Fonctionnement

Chaque case correspond à une variable booléenne. Les contraintes de lignes, de colonnes et de diagonales sont générées pour empêcher deux reines de s'attaquer.

Pour deux cases incompatibles A et B, on a :

    ¬(A ∧ B) = ¬A ∨ ¬B

On ajoute également une clause par ligne pour imposer la présence d'au moins une reine. On obtient ainsi exactement n reines.

Les clauses CNF sont ensuite envoyées au solveur SAT. Si une solution existe, les positions des reines sont récupérées et affichées sur l'échiquier.

## Lancement

Installer la dépendance :

    pip install -r requirements.txt

Lancer le programme :

    python main.py

## Fichiers

- main.py : lancement du programme
- solver.py : génération des clauses et résolution SAT
- interface.py : interface graphique
- tests.py : tests du solveur

## Résultats

### n = 4

![4 reines](screenshots/4.webp)

### n = 8

![8 reines](screenshots/8.webp)

### n = 3 (pas de solution)

![3 reines](screenshots/3.webp)

## Tests

    python tests.py

Les tests ont été effectués pour n = 1, 2, 3, 4, 5, 8, 10, 15 et 20. Tous les tests passent correctement.

Matéo Demonte
