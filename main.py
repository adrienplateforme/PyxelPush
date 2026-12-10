# -------------------------
# LANCEMENT DU JEU
# -------------------------

import pyxel
import etat
from count_levels import count_levels
from load_level import load_level
from update import update
from draw import draw

if __name__ == "__main__":

    etat.nb_levels = count_levels()

    if etat.nb_levels == 0:
        print("Aucun niveau trouve dans " + etat.LEVEL_FOLDER + " (niveau1.txt, niveau2.txt, ...)")
    else:
        load_level()
        pyxel.init(etat.width * etat.TILE_SIZE, etat.height * etat.TILE_SIZE + 25, title="Pyxel Push")
        pyxel.run(update, draw)
