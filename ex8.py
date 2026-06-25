# ÉNONCÉ :
# Liste de dictionnaires modeles
# Boucle, affiche seulement accuracy >= 0.90
# Affiche le nombre de modèles qui passent le seuil

modeles = [
    {"nom": "iris-v1", "accuracy": 0.75},
    {"nom": "iris-v2", "accuracy": 0.92},
    {"nom": "iris-v3", "accuracy": 1.0},
    {"nom": "llm-api", "accuracy": 0.65}
]

compteur = 0
for mod in modeles:
    if mod["accuracy"] >= 0.90:
        print(mod)
        compteur += 1
print(f"Nbre model : {compteur}")
