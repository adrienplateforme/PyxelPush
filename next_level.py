import variable
from load_level import load_level

def next_level():

    if variable.current_level < variable.nb_levels:
        variable.current_level = variable.current_level + 1
        load_level()
    else:
        variable.game_finished = True
