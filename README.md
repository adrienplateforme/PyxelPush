# PyxelPush - Sokoban en 5 jours

PyxelPush est un petit jeu de réflexion en Python, réalisé avec la bibliothèque **Pyxel**.

## Le jeu

Vous contrôlez un personnage enfermé dans un entrepôt.
Votre mission : **pousser toutes les caisses sur les cibles**.

- On peut **pousser** une caisse, mais pas la **tirer**.
- On ne peut pousser **qu'une caisse à la fois**.
- Une caisse contre un mur ou une autre caisse ne bouge plus.

Quand toutes les cibles ont une caisse, le niveau est gagné : appuyez sur `Entrée` pour passer au suivant.
Après le dernier niveau, le message « Tous les niveaux sont termines ! » s'affiche.

Le jeu contient **3 niveaux**. Essayez de les finir avec le moins de coups possible !

## Les commandes

| Touche | Action |
|---|---|
| ⬆️ ⬇️ ⬅️ ➡️ | se déplacer / pousser une caisse |
| `R` | recommencer le niveau |
| `Entrée` ou `Espace` | niveau suivant (après une victoire) |
| `Q` ou `Échap` | quitter (à n'importe quel moment) |

## À l'écran

| Élément | Apparence |
|---|---|
| Joueur | rond rose |
| Caisse | carré orange |
| Caisse sur une cible | carré jaune |
| Cible | petit rond rouge |
| Mur | case grise |

En bas de l'écran : le rappel des touches, le **nombre de coups** joués dans le niveau et le **record** du niveau.

## Les sons

| Moment | Son |
|---|---|
| un pas | petit son doux |
| pousser une caisse | bruit sourd |
| une caisse arrive sur une cible | deux notes qui montent |
| niveau gagné | petite mélodie de victoire |

Les sons sont créés dans `load_sounds.py` avec l'éditeur de sons de Pyxel (notes, instruments, volumes).

## Les records

Quand vous gagnez un niveau avec moins de coups que votre record, le nouveau record est enregistré
dans le fichier `scores.txt` (créé automatiquement à la première victoire).
Le message **« Nouveau record ! »** s'affiche alors dans le cadre de victoire.
Les records sont gardés d'une partie à l'autre.

Pour remettre les records à zéro, supprimez simplement le fichier `scores.txt`.

## Installation

Il faut **Python 3** installé sur l'ordinateur.

### Sans environnement virtuel

```bash
pip install pyxel
```

### Avec un environnement virtuel (conseillé)

Dans le dossier du projet :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pyxel
```

> Sous Windows, remplacez la 2e ligne par : `.venv\Scripts\activate`

## Lancer le jeu

```bash
python main.py
```

## Ajouter un niveau

Tous les niveaux sont dans un seul fichier : `levels/niveaux.txt`.

Pour ajouter un niveau, allez à la fin du fichier et ajoutez :

1. une **ligne vide** (elle sépare deux niveaux)
2. un commentaire `; Niveau 4` (facultatif : les lignes qui commencent par `;` sont ignorées)
3. la carte du niveau

```
; Niveau 4
##########
#  @ $ . #
##########
```

Le jeu trouve le nouveau niveau tout seul. Conseils :

- toutes les lignes d'un niveau doivent avoir **la même longueur** ;
- gardez des niveaux de **10 × 10** cases, la taille de la fenêtre du jeu ;
- pas de ligne vide **au milieu** d'un niveau.

Symboles à utiliser :

| Symbole | Signification |
|---|---|
| `#` | mur |
| espace | sol |
| `@` | joueur |
| `$` | caisse |
| `.` | cible |
| `*` | caisse sur une cible |
| `+` | joueur sur une cible |
