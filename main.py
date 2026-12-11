# -------------------------
# LANCEMENT DU JEU
# -------------------------

import pyxel
import variable
from read_levels import read_levels
from load_level import load_level
from load_scores import load_scores
from load_sounds import load_sounds
from check_levels import check_levels
from update import update
from draw import draw

if __name__ == "__main__":

    variable.levels = read_levels()
    variable.nb_levels = len(variable.levels)
    load_scores()
    check_levels()

    if variable.error == "":
        load_level()
        pyxel.init(variable.width * variable.TILE_SIZE, variable.height * variable.TILE_SIZE + 25, title="Pyxel Push")
    else:
        print(variable.error)
        pyxel.init(240, 265, title="Pyxel Push")

    load_sounds()
    pyxel.run(update, draw)
