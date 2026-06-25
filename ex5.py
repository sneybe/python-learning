# ÉNONCÉ :
# Liste accuracies = [0.75, 0.92, 0.88, 1.0, 0.65]
# Boucle for : affiche chaque valeur
# "BON" si >= 0.90, sinon "INSUFFISANT"

accuracies = [0.75, 0.92, 0.88, 1.0, 0.65]
for accuracy in accuracies:
    print(accuracy)
    if accuracy >= 0.90:
        print("BON")
    else:
        print("INSUFFISANT")
