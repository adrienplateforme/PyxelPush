# -------------------------
# PARAMETRES ET ETAT DU JEU
# -------------------------
# Toutes les variables partagées entre les fichiers sont ici.
# Dans les autres fichiers, on y accède avec : variable.nom_de_la_variable

TILE_SIZE = 24                        # taille d'une case (pixels)
LEVEL_FILE = "./levels/niveaux.txt"   # fichier des niveaux
SCORE_FILE = "scores.txt"             # fichier des records

current_level = 1       # niveau en cours
nb_levels = 0           # nombre de niveaux
levels = []             # tous les niveaux
game_finished = False   # tous les niveaux finis ?

grid = []               # la carte (murs)
player = None           # position du joueur [x, y]
boxes = []              # positions des caisses
targets = []            # positions des cibles
width = 0               # largeur de la carte
height = 0              # hauteur de la carte
moves = 0               # coups joués
best_scores = {}        # records, ex : {1: 18}
new_record = False      # nouveau record ?
error = ""              # message d'erreur ("" = aucune)
