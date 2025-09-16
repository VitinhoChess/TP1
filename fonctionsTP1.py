# MODULE
# TP1 Victor Bianchi Groupe 1

import numpy as np
import math
from multipledispatch import dispatch



def distance_robuste(v1, v2, v3):
    liste = [v1, v2, v3]
    mediane = np.median(liste) # calcul mediane

    for n in liste:
        if n > mediane*1.5 or n < mediane*0.5: # filtrage si val +/- 50% de mediane
            liste.remove(n)
            
    if len(liste) <= 1: # cas extrême
        print("erreur des 3 capteurs")
        return -1
        
    moyenneRobuste = np.mean(liste) # calcul de distance moyenne avec valeurs restantes

    return moyenneRobuste

def cout_deplacement(x1, y1, x2, y2, terrain):
    start = [x1, y1]
    end = [x2, y2]
    dist = math.dist(start, end)

    if terrain == 'R':
        return dist
    if terrain == 'H':
        return dist*1.5
    if terrain == 'S':
        return dist*2
    if terrain == 'O':
        return dist*3
    else: 
        print("terrain non conforme")
        return 0


def temps_trajet(x1, y1, x2, y2, terrain):
    start = [x1, y1]
    end = [x2, y2]
    dist = math.dist(start, end)

    if terrain == 'R':
        return dist/2
    if terrain == 'H':
        return dist/1.5
    if terrain == 'S':
        return dist
    if terrain == 'O':
        return dist/0.5
    else: 
        print("terrain non conforme")
        return 0

class Position(object):
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Position):
            return Position(self.x + other.x, self.y + other.y)

    def afficher_pos(self):
        print(f"Position({self.x}, {self.y})")

    def distance_vers(self, pos):
        start = [self.x, self.y]
        end = [pos.x, pos.y]
        return math.dist(start, end)


class Robot(object):
    def __init__(self, pos = None): # nul si pas d'argument
        self.pos = pos if pos else Position()

    def afficher(self):
        (self.pos).afficher_pos()
    

    def avancer_droite(self, n):
        self.pos.x = self.pos.x + n
    def avancer_haut(self, n):
        (self.pos).y = (self.pos).y + n

    def distance_vers_autre_robot(self, robCible):
        start = [self.pos.x, self.pos.y]
        end = [robCible.pos.x, robCible.pos.y]
        dist = math.dist(start, end)
        print(dist)
        return dist

    def aller_vers(self, posCible):
        distH = posCible.x - self.pos.x
        distV = posCible.y - self.pos.y

        self.avancer_droite(distH)
        self.avancer_haut(distV)
        
class Cible(object):
    def __init__(self, positionCible, nom):
        self.positionCible = positionCible 
        self.nom = nom
    def est_atteteinte_par(self, robot):
        print("fill")








