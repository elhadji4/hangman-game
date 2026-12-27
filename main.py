#!/usr/bin/env python3
"""Jeu du pendu en console.

Le programme utilise uniquement la bibliothèque standard de Python.
Le joueur choisit une difficulté, puis propose des lettres pour retrouver
un mot français. Les accents sont normalisés : proposer « e » permet par
exemple de découvrir à la fois E et É.
"""

from __future__ import annotations

import argparse
import random
import sys
import unicodedata
from dataclasses import dataclass


# Chaque mot est associé à une catégorie affichée comme indice.
MOTS = [
    ("FORÊT", "Nature"),
    ("PLUIE", "Nature"),
    ("GIRAFE", "Animaux"),
    ("PINGOUIN", "Animaux"),
    ("CROCODILE", "Animaux"),
    ("KANGOUROU", "Animaux"),
    ("MONTAGNE", "Nature"),
    ("RIVIÈRE", "Nature"),
    ("TEMPÊTE", "Nature"),
    ("CHOCOLAT", "Cuisine"),
    ("CROISSANT", "Cuisine"),
    ("FROMAGE", "Cuisine"),
    ("AUBERGINE", "Cuisine"),
    ("CANAPÉ", "Maison"),
    ("FENÊTRE", "Maison"),
    ("ASPIRATEUR", "Maison"),
    ("BIBLIOTHÈQUE", "Maison"),
    ("PYTHON", "Technologie"),
    ("ORDINATEUR", "Technologie"),
    ("ALGORITHME", "Technologie"),
    ("PROGRAMMATION", "Technologie"),
    ("INTELLIGENCE", "Technologie"),
    ("CAMION", "Supply chain"),
    ("PALETTE", "Supply chain"),
    ("ENTREPÔT", "Supply chain"),
    ("INVENTAIRE", "Supply chain"),
    ("LOGISTIQUE", "Supply chain"),
    ("FOURNISSEUR", "Supply chain"),
    ("LIVRAISON", "Supply chain"),
    ("STOCKAGE", "Supply chain"),
    ("TRANSPORT", "Supply chain"),
    ("PRÉVISION", "Supply chain"),
    ("POMPIER", "Métiers"),
    ("BOULANGER", "Métiers"),
    ("ARCHITECTE", "Métiers"),
    ("INGÉNIEUR", "Métiers"),
    ("VALISE", "Voyage"),
    ("PASSEPORT", "Voyage"),
    ("AÉROPORT", "Voyage"),
    ("DESTINATION", "Voyage"),
    ("FOOTBALL", "Sport"),
    ("NATATION", "Sport"),
    ("CYCLISME", "Sport"),
    ("ESCALADE", "Sport"),
    ("CRAYON", "École"),
    ("LIVRE", "École"),
    ("DICTIONNAIRE", "École"),
    ("MATHÉMATIQUES", "École"),
    ("PROFESSEUR", "École"),
    ("TABLE", "Maison"),
    ("AVION", "Voyage"),
    ("TRAIN", "Voyage"),
    ("STOCK", "Supply chain"),
]


@dataclass(frozen=True)
class Difficulte:
    """Paramètres d'un niveau de difficulté."""

    nom: str
    erreurs_max: int
    longueur_min: int
    longueur_max: int


DIFFICULTES = {
    "facile": Difficulte("Facile", 7, 3, 6),
    "moyen": Difficulte("Moyen", 6, 7, 9),
    "difficile": Difficulte("Difficile", 5, 10, 30),
}


# Le dessin comporte huit états : aucun trait, puis un trait par erreur
# jusqu'au maximum théorique de sept erreurs.
ETAPES_PENDU = [
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
    DERNIÈRE CHANCE PASSÉE
    =========
    """,
]


def normaliser_texte(texte: str) -> str:
    """Retire les accents et passe un texte en majuscules.

    Exemples : « É » devient « E », « ç » devient « C ».
    """

    decompose = unicodedata.normalize("NFD", texte.upper())
    return "".join(
        caractere
        for caractere in decompose
        if unicodedata.category(caractere) != "Mn"
    )


def normaliser_caractere(caractere: str) -> str:
    """Normalise un seul caractère alphabétique."""

    return normaliser_texte(caractere)


def lettres_du_mot(mot: str) -> set[str]:
    """Retourne les lettres normalisées à découvrir dans un mot."""

    return {
        normaliser_caractere(caractere)
        for caractere in mot
        if caractere.isalpha()
    }


def longueur_du_mot(mot: str) -> int:
    """Compte uniquement les lettres, sans les éventuels séparateurs."""

    return sum(1 for caractere in mot if caractere.isalpha())


def choisir_mot(generateur: random.Random, difficulte: Difficulte) -> tuple[str, str]:
    """Choisit un mot adapté au niveau demandé."""

    candidats = [
        (mot, categorie)
        for mot, categorie in MOTS
        if difficulte.longueur_min <= longueur_du_mot(mot) <= difficulte.longueur_max
    ]
    return generateur.choice(candidats)


def mot_masque(mot: str, lettres_proposees: set[str]) -> str:
    """Construit l'affichage du mot avec les lettres déjà trouvées."""

    resultat = []
    for caractere in mot:
        if not caractere.isalpha():
            resultat.append(caractere)
        elif normaliser_caractere(caractere) in lettres_proposees:
            resultat.append(caractere)
        else:
            resultat.append("_")
    return " ".join(resultat)


def dessin_pendu(erreurs: int, erreurs_max: int) -> str:
    """Retourne le dessin correspondant à l'avancement de la partie."""

    if erreurs_max == 7:
        indice = erreurs
    else:
        # Les niveaux plus stricts utilisent la même progression visuelle.
        indice = round(erreurs * 7 / erreurs_max)
    return ETAPES_PENDU[min(indice, 7)]


def demander_difficulte() -> Difficulte | None:
    """Affiche le menu de sélection du niveau."""

    print("\nChoisis une difficulté :")
    print("  1. Facile    — mots courts, 7 erreurs")
    print("  2. Moyen     — mots intermédiaires, 6 erreurs")
    print("  3. Difficile — mots longs, 5 erreurs")

    correspondances = {
        "1": "facile",
        "facile": "facile",
        "2": "moyen",
        "moyen": "moyen",
        "3": "difficile",
        "difficile": "difficile",
    }

    while True:
        try:
            choix = input("Ton choix (1, 2 ou 3) : ").strip().lower()
        except EOFError:
            print("\nAu revoir !")
            return None

        if choix in correspondances:
            return DIFFICULTES[correspondances[choix]]
        print("Choix invalide : entre 1, 2 ou 3.")


def jouer_une_partie(
    generateur: random.Random, difficulte: Difficulte
) -> bool | None:
    """Joue une partie.

    Retourne True pour une victoire, False pour une défaite et None si la
    saisie se termine prématurément (par exemple avec Ctrl+D).
    """

    mot, categorie = choisir_mot(generateur, difficulte)
    lettres_a_trouver = lettres_du_mot(mot)
    lettres_proposees: set[str] = set()
    erreurs = 0

    print("\n" + "=" * 52)
    print(f"Nouvelle partie — niveau {difficulte.nom}")
    print(f"Catégorie : {categorie}")
    print(f"Mot de {longueur_du_mot(mot)} lettres — {difficulte.erreurs_max} erreurs maximum")

    while erreurs < difficulte.erreurs_max:
        print(dessin_pendu(erreurs, difficulte.erreurs_max))
        print(f"Mot : {mot_masque(mot, lettres_proposees)}")
        print(f"Erreurs : {erreurs}/{difficulte.erreurs_max}")
        if lettres_proposees:
            print("Lettres proposées : " + ", ".join(sorted(lettres_proposees)))
        else:
            print("Lettres proposées : aucune")

        try:
            saisie = input("Propose une lettre : ").strip()
        except EOFError:
            print("\nPartie interrompue.")
            return None

        lettre = normaliser_texte(saisie)
        if len(lettre) != 1 or not lettre.isalpha():
            print("Entre une seule lettre, sans chiffre ni symbole.")
            continue

        if lettre in lettres_proposees:
            print(f"Tu as déjà proposé la lettre {lettre}. Aucune pénalité.")
            continue

        lettres_proposees.add(lettre)
        if lettre in lettres_a_trouver:
            print(f"Bonne lettre : {lettre}.")
            if lettres_a_trouver.issubset(lettres_proposees):
                print(dessin_pendu(erreurs, difficulte.erreurs_max))
                print(f"Mot : {mot_masque(mot, lettres_proposees)}")
                print(f"\n🎉 Victoire ! Le mot était : {mot}")
                return True
        else:
            erreurs += 1
            print(f"La lettre {lettre} n'est pas dans le mot.")
            if erreurs >= difficulte.erreurs_max:
                print(dessin_pendu(erreurs, difficulte.erreurs_max))
                print(f"Mot : {mot_masque(mot, lettres_proposees)}")
                print(f"\n💀 Défaite ! Le mot était : {mot}")
                return False

    return False


def demander_rejouer() -> bool:
    """Demande si le joueur souhaite commencer une autre partie."""

    while True:
        try:
            reponse = input("\nRejouer ? (o/n) : ").strip().lower()
        except EOFError:
            print("\nAu revoir !")
            return False

        if reponse in {"o", "oui", "y", "yes"}:
            return True
        if reponse in {"n", "non", "no"}:
            return False
        print("Réponds par o pour oui ou n pour non.")


def analyser_arguments() -> argparse.Namespace:
    """Lit les options facultatives de la ligne de commande."""

    analyseur = argparse.ArgumentParser(description="Jeu du pendu en français.")
    analyseur.add_argument(
        "--difficulte",
        choices=sorted(DIFFICULTES),
        help="niveau à utiliser sans afficher le menu",
    )
    analyseur.add_argument(
        "--seed",
        type=int,
        help="graine aléatoire, utile pour reproduire une partie ou tester le jeu",
    )
    return analyseur.parse_args()


def main() -> int:
    """Point d'entrée du jeu."""

    arguments = analyser_arguments()
    generateur = random.Random(arguments.seed)

    print("=" * 52)
    print("🎯 JEU DU PENDU")
    print("Devine le mot avant d'utiliser toutes tes erreurs.")
    print("Astuce : les accents sont simplifiés (É se devine avec E).")

    if arguments.difficulte:
        difficulte = DIFFICULTES[arguments.difficulte]
    else:
        difficulte = demander_difficulte()
        if difficulte is None:
            return 0

    parties_gagnees = 0
    parties_perdues = 0

    while True:
        resultat = jouer_une_partie(generateur, difficulte)
        if resultat is None:
            break
        if resultat:
            parties_gagnees += 1
        else:
            parties_perdues += 1

        print(
            "Score de la session : "
            f"{parties_gagnees} victoire(s), {parties_perdues} défaite(s)."
        )
        if not demander_rejouer():
            break

    print(
        "\nMerci d'avoir joué ! Score final : "
        f"{parties_gagnees} victoire(s), {parties_perdues} défaite(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
