# Les types de base
nom = "Samba"
age = 30
salaire = 95000.50
mlops = True

print(nom)
print(age)
print(salaire)
print(mlops)
print(type(nom))
print(type(age))

# Une liste c'est comme un tableau
outils_mlops = ["MLflow", "Docker", "Kubernetes", "Helm", "Terraform"]

# Afficher la liste
print(outils_mlops)

# Afficher le premier élément
print(outils_mlops[0])

# Afficher le dernier élément
print(outils_mlops[-1])

# Combien d'éléments ?
print(len(outils_mlops))

# Ajouter un élément
outils_mlops.append("SageMaker")
print(outils_mlops)

# Un dictionnaire = clé → valeur
# Comme un JSON !
modele = {
    "nom": "iris-model",
    "accuracy": 1.0,
    "framework": "sklearn",
    "deploye": True
}

# Afficher tout
print(modele)

# Accéder à une valeur
print(modele["accuracy"])
print(modele["nom"])

# Ajouter une clé
modele["version"] = "1.0.0"
print(modele)


# Une fonction Bloc reutilisable

def calculer_accuray(predictions, total):
    accuray = predictions / total
    return accuray

resultat = calculer_accuray(65, 100)
print(f"Accuray : {resultat}")

resultat2 = calculer_accuray(100, 100)
print(f"Accuray : {resultat2}")

# Fonction avec valeur par défaut
def creer_model(nom, version = "1.0.0", deploy = True):
    return {
        "nom": nom,
        "version": version,
        "deploy": deploy
    }
#appels
m1=creer_model("iris-model")
m2=creer_model("llm-api",version="2.0.0", deploy= True)
print(m1)
print(m2)

def evaluer_modele(accuray):
    if accuray >= 0.95:
        statut = "Ecellent"
        deploy = True
    elif accuray >= 0.80:
        statut = "Acceptable"
        deploy = True
    else:
        statut = "Insuffisant"
        deploy = False
    return {
        "statut": statut,
        "accuray": accuray,
        "deploy": deploy
    }
print(evaluer_modele(1.0))
print(evaluer_modele(0.85))
print(evaluer_modele(0.65))

# Liste de modèles à évaluer
modeles = [ 
    {"nom": "Iris-v1", "accuray": 0.75},
    {"nom": "Iris-v2", "accuray": 0.95},
    {"nom": "Iris-v3", "accuray": 1.0},
    {"nom": "iris-v4", "accuray": 0.88}
]

# Boucle for
print(" === Evaluation des modeles === ")
for models in modeles:
    if models["accuray"] >= 0.90:
        print(f" {models['nom']}, {models['accuray']} -> A deployer! ")
    else: print(f"{models['nom']}, {models['accuray']} -> A Ameliorer! ")