import pyxel

def load_sounds():
    pyxel.sounds[0].set("c2", "t", "3", "f", 4)                  # pas
    pyxel.sounds[1].set("g1c1", "n", "54", "nf", 5)              # caisse poussée
    pyxel.sounds[2].set("c3g3", "s", "5", "nf", 6)               # caisse sur une cible
    pyxel.sounds[3].set("c3e3g3c4r", "p", "6", "nnnfn", 10)      # victoire
