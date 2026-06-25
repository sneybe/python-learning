# ÉNONCÉ :
# Fonction evaluer_accuracy(accuracy) qui retourne :
# "EXCELLENT" si >= 0.95, "BON" si >= 0.80, sinon "INSUFFISANT"
# Teste avec 1.0, 0.85, 0.60

def evaluer_accuracy(accuracy: float):
    if accuracy >= 0.95:
        return "EXCELLENT"
    elif accuracy >= 0.80:
        return "BON"
    else:
        return "INSUFFISANT"

print(evaluer_accuracy(1.0))
print(evaluer_accuracy(0.85))
print(evaluer_accuracy(0.60))
