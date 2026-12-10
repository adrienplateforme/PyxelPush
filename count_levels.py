import os
from level_filename import level_filename

def count_levels():
    # Compte les fichiers niveau1.txt, niveau2.txt, ... qui se suivent
    number = 0
    while os.path.exists(level_filename(number + 1)):
        number = number + 1
    return number
