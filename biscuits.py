#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Ouvre un biscuit chinois dans le terminal."""

import argparse
import json
import random
import shutil
import sys
import textwrap
from pathlib import Path


CATALOGUE = Path(__file__).resolve().with_name("catalogue")


def charger(nom):
    with (CATALOGUE / nom).open(encoding="utf-8") as fichier:
        collections = json.load(fichier)
    return [(texte, source) for source, textes in collections.items() for texte in textes]


def ouvrir(phrases, dessins, colonnes, lignes, sources=False):
    phrase, recueil = random.choice(phrases)
    papier = textwrap.wrap(phrase, width=max(1, min(64, colonnes)), break_on_hyphens=False)
    hauteur = max(1, lignes - len(papier) - 2)
    disponibles = []
    for dessin, galerie in dessins:
        traits = dessin.splitlines()
        largeur = max(map(len, traits))
        if largeur <= colonnes and len(traits) <= hauteur:
            disponibles.append((traits, largeur, galerie))

    if disponibles:
        traits, largeur, galerie = random.choice(disponibles)
    elif colonnes >= 2:
        traits, largeur, galerie = ["<3"], 2, "biscuits (petit cœur)"
    else:
        traits, largeur, galerie = [], 0, None

    bloc = max(largeur, max(map(len, papier)))
    marge = " " * ((bloc - largeur) // 2)
    rendu = [marge + trait if trait else "" for trait in traits]
    if traits:
        rendu.append("")
    rendu.extend(ligne.center(bloc).rstrip() for ligne in papier)
    if sources:
        rendu.append("")
        credits = ["Phrase — " + recueil]
        if galerie:
            credits.append("Dessin — " + galerie)
        for credit in credits:
            rendu.extend(textwrap.wrap(credit, width=max(1, colonnes)))
    return "\n".join(rendu)


def main():
    parser = argparse.ArgumentParser(
        prog="biscuits", description=__doc__, add_help=False,
        usage="biscuits [--sources] [--stats] [-h]",
    )
    groupe = parser.add_argument_group("Options")
    groupe.add_argument("-h", "--aide", "--help", action="help", help="afficher cette aide")
    groupe.add_argument("--sources", action="store_true", help="créditer la phrase et le dessin du tirage")
    groupe.add_argument("--stats", action="store_true", help="compter les phrases et les dessins du catalogue")
    options = parser.parse_args()
    phrases = charger("phrases.json")
    dessins = charger("dessins.json")
    if options.stats:
        print(f"{len(phrases)} phrases en français · {len(dessins)} dessins ASCII")
        return
    taille = shutil.get_terminal_size(fallback=(80, 24))
    rendu = ouvrir(phrases, dessins, taille.columns, taille.lines, options.sources)
    if sys.stdout.isatty():
        # Efface l’écran et replace le curseur en haut à gauche.
        sys.stdout.write("\x1b[2J\x1b[H")
    print(rendu)


if __name__ == "__main__":
    main()
