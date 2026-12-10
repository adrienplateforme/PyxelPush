# -------------------------
# PARAMETRES ET ETAT DU JEU
# -------------------------
# Toutes les variables partagées entre les fichiers sont ici.
# Dans les autres fichiers, on y accède avec : variable.nom_de_la_variable

TILE_SIZE = 24
LEVEL_FILE = "./levels/niveaux.txt"
SCORE_FILE = "scores.txt"

current_level = 1
nb_levels = 0
levels = []        # tous les niveaux lus dans le fichier
game_finished = False

grid = []
player = None
boxes = []
targets = []
width = 0
height = 0
moves = 0      # nombre de coups joués dans le niveau
best_scores = {}   # meilleurs scores, exemple : {1: 18, 2: 42}
new_record = False # True si le dernier niveau gagné a battu le record
error = ""         # message d'erreur sur les niveaux ("" = pas d'erreur)
