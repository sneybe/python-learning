# ÉNONCÉ :
# Fonction filtrer_modeles(modeles, seuil)
# Retourne une NOUVELLE liste avec accuracy >= seuil
# Teste avec seuil 0.90 et 0.70

modeles = [
    {"nom": "iris-v1", "accuracy": 0.75},
    {"nom": "iris-v2", "accuracy": 0.92},
    {"nom": "iris-v3", "accuracy": 1.0},
    {"nom": "llm-api", "accuracy": 0.65}
]

def filtrer_modeles(modeles: list, seuil: float):
    resultats = []
    for mod in modeles:
        if mod["accuracy"] >= seuil:
            resultats.append(mod)
    return resultats

print(filtrer_modeles(modeles, 0.90))
print(filtrer_modeles(modeles, 0.70))
