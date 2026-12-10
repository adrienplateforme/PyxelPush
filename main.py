# -------------------------
# LANCEMENT DU JEU
# -------------------------

import pyxel
import variable
from count_levels import count_levels
from load_level import load_level
from update import update
from draw import draw

if __name__ == "__main__":

    variable.nb_levels = count_levels()

    if variable.nb_levels == 0:
        print("Aucun niveau trouve dans " + variable.LEVEL_FOLDER + " (niveau1.txt, niveau2.txt, ...)")
    else:
        load_level()
        pyxel.init(variable.width * variable.TILE_SIZE, variable.height * variable.TILE_SIZE + 25, title="Pyxel Push")
        pyxel.run(update, draw)
