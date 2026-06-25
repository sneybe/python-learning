class Monitoring:
    def __init__(self, nom_projet):
        self.historique = []
        self.nom_projet = nom_projet

    def verifier_modele(self, nom_modele, accuracy):
        try:
         if accuracy < 0 or accuracy > 1:
            raise ValueError("Accuracy invalide")
         else:
            self.historique.append({"nom": nom_modele, "accuracy": accuracy})
        except ValueError as e:
             print(f"Erreur : {e}")
   
    def meilleur_modele(self):
       return max(self.historique, key=lambda h: h["accuracy"])
    
    def rapport(self):
        print(f"Rapport : {self.nom_projet}")
        for hists in self.historique:
            nom = hists["nom"]
            accuracy = hists["accuracy"]
            if accuracy >= 0.90:
              print(f"{nom} : {accuracy}")
            else:
                print(f"{nom}, {accuracy}")

ml = Monitoring("Projet_Iris")
ml.verifier_modele("ML1", 0.92)
ml.verifier_modele("ML2", 0.75)
ml.verifier_modele("ML3", 1)

ml.verifier_modele("ML4", 1.5)
ml.rapport()
print(ml.meilleur_modele())