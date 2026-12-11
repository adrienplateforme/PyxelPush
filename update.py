import pyxel
import variable
from is_won import is_won
from move import move
from restart import restart
from next_level import next_level

def update():
    # Problème avec les niveaux : on peut seulement quitter
    if variable.error != "":
        if pyxel.btnp(pyxel.KEY_Q) or pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()
        return

    if is_won():
        if pyxel.btnp(pyxel.KEY_RETURN) or pyxel.btnp(pyxel.KEY_SPACE):
            next_level()
        if pyxel.btnp(pyxel.KEY_R):
            restart()
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        return

    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    if pyxel.btnp(pyxel.KEY_UP):
        move(0, -1)

    if pyxel.btnp(pyxel.KEY_DOWN):
        move(0, 1)

    if pyxel.btnp(pyxel.KEY_LEFT):
        move(-1, 0)

    if pyxel.btnp(pyxel.KEY_RIGHT):
        move(1, 0)

    if pyxel.btnp(pyxel.KEY_R):
        restart()

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()
