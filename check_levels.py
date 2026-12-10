import os
import variable

def check_levels():
    # 1. Le fichier existe-t-il ?
    if not os.path.exists(variable.LEVEL_FILE):
        variable.error = "Fichier introuvable :\n" + variable.LEVEL_FILE
        return

    # 2. Le fichier contient-il au moins un niveau ?
    if variable.nb_levels == 0:
        variable.error = "Aucun niveau dans le fichier :\n" + variable.LEVEL_FILE
        return

    
