# Biscuits

Ouvrez un biscuit chinois dans votre terminal. À chaque lancement, Biscuits tire une phrase en français et l’accompagne d’un dessin ASCII qui tient dans la fenêtre. Le catalogue contient 674 phrases et 672 dessins et fonctionne entièrement hors ligne.

```text
      /\_____/\
     ( '  '   )
     =( Y )=
       )   (
      (_)-(_)

Tu as un cœur en or.
```

Ce tirage associe un chat de runix à une adaptation française de *Fortune Cookie* de Thomas Reggi. [Crédits du catalogue](catalogue/SOURCES.md)

## Ouvrir son premier biscuit

Biscuits utilise uniquement la bibliothèque standard de Python 3.6 ou ultérieur. Sur la page GitHub du projet, choisissez **Code → Download ZIP**, extrayez l’archive et ouvrez un terminal dans le dossier qui contient `biscuits.py`.

Sur macOS ou Linux, lancez le script avec Python.

```sh
python3 biscuits.py
```

Sous Windows, si le lanceur Python est installé, utilisez `py -3 biscuits.py`. Si vous avez cloné le dépôt sur macOS ou Linux, le raccourci `./biscuits` fonctionne aussi.

## Utilisation

| Commande | Résultat |
| --- | --- |
| `python3 biscuits.py` | Ouvre un nouveau biscuit. |
| `python3 biscuits.py --sources` | Affiche aussi le recueil de la phrase et la galerie du dessin. |
| `python3 biscuits.py --stats` | Affiche le nombre de phrases et de dessins disponibles. |
| `python3 biscuits.py --aide` | Affiche l’aide. Les options `-h` et `--help` sont équivalentes. |

Dans un terminal interactif, chaque tirage efface l’écran. Pour garder un biscuit avec ses crédits, redirigez la sortie vers un fichier texte.

```sh
python3 biscuits.py --sources > mon-biscuit.txt
```

## Contribuer ou signaler un problème

Pour signaler un problème d’affichage, ouvrez une *issue* en précisant la commande, votre terminal, ses dimensions et votre version de Python. Joignez si possible le tirage obtenu avec `--sources`.

Pour proposer une phrase ou un dessin, ajoutez une entrée à la liste de sa source dans le fichier JSON correspondant. Conservez l’encodage UTF-8, les espaces du dessin et la signature de l’artiste. Indiquez dans votre *pull request* la provenance, les conditions de redistribution et toute adaptation. Vérifiez le résultat avec `--stats` et `--sources`. [Phrases](catalogue/phrases.json) · [Dessins](catalogue/dessins.json) · [Sources et notices](catalogue/SOURCES.md)

## Licence et publication

Le script Python est distribué sous [licence MIT](LICENSE). Chaque recueil de phrases et chaque galerie de dessins conserve ses propres conditions.

**La publication du catalogue intégral reste en attente d’autorisations.** Joan G. Stark réserve en particulier ses 496 dessins à l’usage personnel avec signature. Les démarches à effectuer pour cette galerie et les vérifications concernant les autres recueils sont détaillées dans les [notes de publication du catalogue](catalogue/SOURCES.md#avant-la-publication).
