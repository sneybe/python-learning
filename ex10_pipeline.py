# ÉNONCÉ (Ex10) :
# Classe Pipeline avec __init__(nom), ajouter_etape(etape),
# afficher(), executer()
# Crée un pipeline, ajoute 3 étapes, affiche et exécute

# ÉNONCÉ (Ex11 - amélioration) :
# Ajoute self.statut = "En attente"
# Méthodes demarrer() → "En cours", terminer() → "Terminé"
# executer() appelle demarrer() au début, terminer() à la fin
# Vérifie si etapes vide → raise ValueError
# try/except autour, teste pipeline vide ET avec étapes

class Pipeline:
    def __init__(self, nom: str):
        self.etapes = []
        self.nom = nom
        self.statut = "En attente"

    def demarrer(self):
        self.statut = "En cours"
        print(f"- {self.statut}")

    def terminer(self):
        self.statut = "Terminé"
        print(f"- {self.statut}")

    def ajouter_etape(self, etape):
        self.etapes.append(etape)

    def afficher(self):
        print(f"Le nom du pipeline : {self.nom}")
        for etp in self.etapes:
            print(f" - {etp}")

    def executer(self):
        self.demarrer()
        try:
            if self.etapes == []:
                raise ValueError("Le pipeline ne contient aucune étape")
            for etp in self.etapes:
                print(f"Exécution de : {etp}")
        except ValueError as e:
            print(f"Erreur : {e}")
        self.terminer()

# Test 1 — Pipeline avec étapes
pip = Pipeline("MLOPS_PIPELINE")
pip.ajouter_etape("Charger données")
pip.ajouter_etape("Entraîner modèle")
pip.ajouter_etape("Déployer")
pip.afficher()
pip.executer()

print("-" * 40)

# Test 2 — Pipeline vide
pip2 = Pipeline("DEVOPS_PIPELINE")
pip2.afficher()
pip2.executer()
