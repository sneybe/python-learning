# ÉNONCÉ :
# Classe Modele avec attribut nom, accuracy (démarre à 0.0)
# Méthode entrainer(valeur) qui met à jour accuracy

class Modele:
    def __init__(self, nom):
        self.accuracy = 0.0
        self.nom = nom

    def entrainer(self, valeur):
        self.accuracy = valeur
        return self.accuracy

m = Modele("python")
print(m.accuracy)
m.entrainer(0.95)
print(m.accuracy)
