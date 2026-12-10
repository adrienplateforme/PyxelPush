# -------------------------
# PARAMETRES ET ETAT DU JEU
# -------------------------
# Toutes les variables partagées entre les fichiers sont ici.
# Dans les autres fichiers, on y accède avec : variable.nom_de_la_variable

TILE_SIZE = 24
LEVEL_FOLDER = "./levels/"

current_level = 1
nb_levels = 0
game_finished = False

grid = []
player = None
boxes = []
targets = []
width = 0
height = 0
moves = 0      # nombre de coups joués dans le niveau
