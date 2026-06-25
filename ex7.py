# ÉNONCÉ :
# Dictionnaire modele avec nom, version, accuracy, deploye
# Affiche accuracy, change deploye à True
# Ajoute clé framework = "sklearn"
# Affiche le dictionnaire complet

modele = {
    "nom": "iris-model",
    "version": "1.0.0",
    "accuracy": 0.95,
    "deploye": False
}
print(modele["accuracy"])
modele["deploye"] = True
modele["framework"] = "sklearn"
print(modele)
