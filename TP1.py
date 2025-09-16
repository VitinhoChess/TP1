from fonctionsTP1 import distance_robuste, cout_deplacement, temps_trajet
from fonctionsTP1 import Position, Robot

# exo 1.1
print("---EXO1.1---")
print("cas 1 : les 3 capteurs marchent :")
print(distance_robuste(2, 1.9, 2.1))


print("cas 2 : 1 capteur est erroné")
print(distance_robuste(2, 2.1, 15))

print("cas 3 : 2 capteurs sont erronés")
print(distance_robuste(1, 15, 20))

print("cas 4 : 3 capteurs sont erronés")
print(distance_robuste(1, 15, 30))

# exo 1.2
print("---EXO1.2---")

print(cout_deplacement(0, 0, 6, 8, 'R'))

#exo 1.3
print("---EXO1.3---")

print(temps_trajet(0, 0, 6, 8, 'R'))
print("temps en secondes")

# exo 2
print("---EXO2---")

pos1 = Position(1, 6)
pos2 = Position(2, 4)
pos3 = pos1 + pos2

pos3.afficher_pos()

print(pos3.distance_vers(pos2))

# exo 3
print("---EXO3---")

rob1 = Robot(pos1)
rob2 = Robot()

rob1.afficher()
rob2.afficher()

rob2.avancer_droite(4)
rob2.avancer_haut(3)

rob2.afficher()

rob1.distance_vers_autre_robot(rob2)

rob2.aller_vers(rob1.pos)

rob1.distance_vers_autre_robot(rob2)
rob2.afficher()

rob3 = Robot(Position(5, 3))

# exo 4
print("---EXO4---")







