import pyxel

TAILLE = 24

class Jeu:
    def __init__(self):
        self.charger_niveau()
        pyxel.init(
            self.largeur * TAILLE,
            self.hauteur * TAILLE + 25,
            title="Pyxel Push"
        )
        pyxel.run(self.update, self.draw)

    def lire_niveau(self, nom_fichier):
        niveau = []
        with open(nom_fichier, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                niveau.append(ligne.rstrip("\r\n"))
        return niveau

    def charger_niveau(self):
        niveau = self.lire_niveau("niveau1.txt")
        self.carte = []
        self.caisses = []
        self.cibles = []
        self.joueur = None
        self.hauteur = len(niveau)
        self.largeur = len(niveau[0])
        for y in range(self.hauteur):
            ligne = []
            for x in range(self.largeur):
                symbole = niveau[y][x]
                if symbole == "#":
                    ligne.append("#")
                else:
                    ligne.append(" ")
                if symbole == "@":
                    self.joueur = [x, y]
                elif symbole == "$":
                    self.caisses.append([x, y])
                elif symbole == ".":
                    self.cibles.append([x, y])
                elif symbole == "*":
                    self.caisses.append([x, y])
                    self.cibles.append([x, y])
                elif symbole == "+":
                    self.joueur = [x, y]
                    self.cibles.append([x, y])
            self.carte.append(ligne)

    def deplacer(self, dx, dy):
        x = self.joueur[0] + dx
        y = self.joueur[1] + dy
        # Vérifier les limites de la carte
        if x < 0 or x >= self.largeur:
            return
        if y < 0 or y >= self.hauteur:
            return
        # Vérifier les murs
        if self.carte[y][x] == "#":
            return
        # Vérifier si une caisse est présente
        for caisse in self.caisses:
            if caisse == [x, y]:
                nouveau_x = x + dx
                nouveau_y = y + dy
                # Vérifier les limites
                if nouveau_x < 0 or nouveau_x >= self.largeur:
                    return
                if nouveau_y < 0 or nouveau_y >= self.hauteur:
                    return
                # Vérifier le mur derrière la caisse
                if self.carte[nouveau_y][nouveau_x] == "#":
                    return
                # Vérifier si une autre caisse bloque
                if [nouveau_x, nouveau_y] in self.caisses:
                    return
                # Déplacer la caisse
                caisse[0] = nouveau_x
                caisse[1] = nouveau_y
                break
        # Déplacer le joueur
        self.joueur = [x, y]

    def victoire(self):
        for cible in self.cibles:
            if cible not in self.caisses:
                return False
        return True

    def recommencer(self):
        self.charger_niveau()

    def update(self):
        # Quitter le jeu
        if pyxel.btnp(pyxel.KEY_Q) or pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()
        # Recommencer
        if pyxel.btnp(pyxel.KEY_R):
            self.recommencer()
        # Déplacements
        if pyxel.btnp(pyxel.KEY_UP):
            self.deplacer(0, -1)
        elif pyxel.btnp(pyxel.KEY_DOWN):
            self.deplacer(0, 1)
        elif pyxel.btnp(pyxel.KEY_LEFT):
            self.deplacer(-1, 0)
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            self.deplacer(1, 0)

    def draw(self):
        pyxel.cls(0)
        # Dessiner la carte
        for y in range(self.hauteur):
            for x in range(self.largeur):
                if self.carte[y][x] == "#":
                    pyxel.rect(
                        x * TAILLE,
                        y * TAILLE,
                        TAILLE,
                        TAILLE,
                        5
                    )
        # Dessiner les objectifs
        for cible in self.cibles:
            x = cible[0] * TAILLE
            y = cible[1] * TAILLE
            pyxel.circ(
                x + TAILLE // 2,
                y + TAILLE // 2,
                5,
                10
            )
        # Dessiner les caisses
        for caisse in self.caisses:
            x = caisse[0] * TAILLE
            y = caisse[1] * TAILLE
            if caisse in self.cibles:
                couleur = 11
            else:
                couleur = 9
            pyxel.rect(
                x + 2,
                y + 2,
                TAILLE - 4,
                TAILLE - 4,
                couleur
            )
        # Dessiner le joueur
        x = self.joueur[0] * TAILLE
        y = self.joueur[1] * TAILLE
        pyxel.rect(
            x + 4,
            y + 4,
            TAILLE - 8,
            TAILLE - 8,
            12
        )
        # Afficher les commandes
        pyxel.text(
            5,
            self.hauteur * TAILLE + 8,
            "Fleches : bouger   R : recommencer   Q : quitter",
            7
        )
        # Afficher la victoire
        if self.victoire():
            pyxel.text(
                5,
                self.hauteur * TAILLE + 17,
                "BRAVO ! Niveau termine !",
                11
            )


Jeu()
