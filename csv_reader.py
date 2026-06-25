import pandas as pd

# Lire le dataset Iris
df = pd.read_csv("iris_v2.csv")

# Afficher les premières lignes
print("=== Premières lignes ===")
print(df.head())
print("─" * 40)

# Combien de lignes et colonnes ?
print(f"Lignes   : {df.shape[0]}")
print(f"Colonnes : {df.shape[1]}")
print("─" * 40)

# Statistiques
print("=== Statistiques ===")
print(df.describe())
print("─" * 40)

# Compter les espèces
print("=== Espèces ===")
print(df['species'].value_counts())
print("─" * 40)

# Filtrer une espèce
setosa = df[df['species'] == 0]
print("=== Setosa seulement ===")
print(setosa)