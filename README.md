# Hangman Game — Jeu du pendu en Python

Un jeu du pendu complet, en français et dans le terminal. Le joueur doit retrouver un mot avant d'épuiser ses erreurs, pendant que le dessin du pendu se construit progressivement.

## Fonctionnalités

- 53 mots français répartis dans plusieurs catégories : animaux, nature, cuisine, maison, technologie, métiers, voyage, sport, école et supply chain.
- Trois niveaux de difficulté :
  - **Facile** : mots de 3 à 6 lettres, 7 erreurs maximum ;
  - **Moyen** : mots de 7 à 9 lettres, 6 erreurs maximum ;
  - **Difficile** : mots d'au moins 10 lettres, 5 erreurs maximum.
- Dessin du pendu en ASCII, mis à jour à chaque erreur.
- Gestion des lettres déjà proposées, sans pénalité en cas de répétition.
- Gestion des accents : proposer `E` permet de découvrir `E` et `É` ; saisir `é` fonctionne également.
- Catégorie du mot affichée comme indice.
- Possibilité de rejouer et score de session (victoires et défaites).

## Règles

1. Le programme choisit un mot au hasard dans le niveau sélectionné.
2. À chaque tour, propose une seule lettre.
3. Une bonne lettre révèle toutes ses occurrences dans le mot.
4. Une mauvaise lettre ajoute un élément au dessin du pendu et consomme une erreur.
5. La partie est gagnée lorsque toutes les lettres sont découvertes, et perdue lorsque le nombre maximal d'erreurs est atteint.

## Lancer le jeu

Aucune dépendance externe n'est nécessaire : Python 3 suffit.

```bash
python3 main.py
```

Le jeu affiche alors un menu permettant de choisir la difficulté.

Il est aussi possible de choisir directement le niveau :

```bash
python3 main.py --difficulte facile
python3 main.py --difficulte moyen
python3 main.py --difficulte difficile
```

Pour reproduire une partie précise, notamment pendant les tests, une graine aléatoire peut être fournie :

```bash
python3 main.py --difficulte facile --seed 7
```

## Exemple de partie

Extrait d'une exécution réelle obtenue avec la commande `python3 main.py --difficulte facile --seed 7` :

```text
====================================================
🎯 JEU DU PENDU
Devine le mot avant d'utiliser toutes tes erreurs.
Astuce : les accents sont simplifiés (É se devine avec E).

====================================================
Nouvelle partie — niveau Facile
Catégorie : Supply chain
Mot de 6 lettres — 7 erreurs maximum

      +---+
      |   |
          |
          |
          |
          |
    =========

Mot : _ _ _ _ _ _
Erreurs : 0/7
Lettres proposées : aucune
Propose une lettre : Bonne lettre : C.

Mot : C A M I O N

🎉 Victoire ! Le mot était : CAMION
Score de la session : 1 victoire(s), 0 défaite(s).
```

Un second test avec les lettres `B`, `D`, `E`, `F`, `G`, `H` et `J` vérifie le chemin de défaite : le dessin se complète en sept erreurs et le programme annonce le mot `CAMION`.

Les tests effectués avant publication comprennent :

- la compilation de `main.py` avec `python3 -m py_compile main.py` ;
- une partie gagnée complète alimentée par l'entrée standard ;
- une partie perdue complète alimentée par l'entrée standard ;
- une partie avec le mot accentué `CANAPÉ`, gagnée en proposant notamment `é`.

## Technologies

- Python 3
- Bibliothèque standard uniquement (`argparse`, `random`, `unicodedata`, `dataclasses`)

Il n'y a donc pas de fichier `requirements.txt` : aucune installation de package n'est requise.

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.
