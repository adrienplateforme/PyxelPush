import pyxel
import variable

def draw_error():
    # Écran affiché à la place du jeu quand les niveaux ont un problème
    pyxel.cls(0)

    pyxel.text(10, 20, "PROBLEME AVEC LES NIVEAUX", 8)

    # Le message peut tenir sur plusieurs lignes grâce à "\n"
    pyxel.text(10, 50, variable.error, 7)

    pyxel.text(10, 100, "Corrige le fichier des niveaux", 6)
    pyxel.text(10, 110, "puis relance le jeu.", 6)

    pyxel.text(10, 140, "Q : quitter", 7)
