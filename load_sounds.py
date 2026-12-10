import pyxel

def load_sounds():
    # Crée les sons du jeu. À appeler APRÈS pyxel.init().
    # sounds[n].set(notes, instruments, volumes, effets, vitesse)
    #   notes       : "c3" = do de l'octave 3, "r" = silence
    #   instruments : t = triangle, s = carré, p = pulse, n = bruit
    #   volumes     : de 0 (muet) à 7 (fort)
    #   effets      : n = aucun, s = glissé, v = vibrato, f = fondu
    #   vitesse     : plus le nombre est grand, plus le son est lent

    pyxel.sounds[0].set("c2", "t", "3", "f", 4)                  # pas
    pyxel.sounds[1].set("g1c1", "n", "54", "nf", 5)              # caisse poussée
    pyxel.sounds[2].set("c3g3", "s", "5", "nf", 6)               # caisse sur une cible
    pyxel.sounds[3].set("c3e3g3c4r", "p", "6", "nnnfn", 10)      # victoire
