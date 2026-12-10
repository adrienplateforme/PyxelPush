# -------------------------
# LANCEMENT DU JEU
# -------------------------

import pyxel
import variable
from read_levels import read_levels
from load_level import load_level
from load_scores import load_scores
from update import update
from draw import draw

if __name__ == "__main__":

    variable.levels = read_levels()
    variable.nb_levels = len(variable.levels)
    load_scores()

    if variable.nb_levels == 0:
        print("Aucun niveau trouve dans " + variable.LEVEL_FILE)
    else:
        load_level()
        pyxel.init(variable.width * variable.TILE_SIZE, variable.height * variable.TILE_SIZE + 25, title="Pyxel Push")
        pyxel.run(update, draw)
