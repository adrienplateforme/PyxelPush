import etat
from load_level import load_level

def next_level():

    if etat.current_level < etat.nb_levels:
        etat.current_level = etat.current_level + 1
        load_level()
    else:
        etat.game_finished = True
