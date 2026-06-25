# ÉNONCÉ :
# Crée une liste serveurs = ["devops", "k8s", "monitoring"]
# Affiche le premier, le dernier
# Ajoute "backup"
# Affiche la liste complète et le nombre de serveurs

serveurs = ["devops", "k8s", "monitoring"]
print(serveurs[0])
print(serveurs[2])
serveurs.append("backup")
print(serveurs)
print(len(serveurs))
