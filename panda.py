import pandas as pd
# Creer un Dataframe (comme une table Excel)

data = {
    "modele": ["iris-v1", "iris-v2", "iris-v3", "llm-api"],
    "version":["1.0","2.0","3.0","1.0"],
    "accuracy": [0.75, 0.92, 1.0, 0.88],
    "deploye": [False, True, True, False]
}

df = pd .DataFrame(data)

# Afficher le DataFrame

print(df)
print("--" * 40)

# statistiques
print(f"Accuracy moyenne : {df['accuracy'].mean():.2f}")
print(f"Meilleure accuracy : {df['accuracy'].max()}")
print(f"Pire accuracy : {df['accuracy'].min()}")
print("─" * 40)

# Filtrer les modèles déployés
deployes = df[df["deploye"] == True]
print("Modèles déployés :")
print(deployes)