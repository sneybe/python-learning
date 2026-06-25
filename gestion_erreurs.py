def charger_modele(chemin):
    try:
        # Simuler le chargemnent
        if not chemin.endswith(".pkl"):
            raise ValueError("le fichier doit etre .pkl !")
        print(f"Modele charge depuis {chemin}")
        return True
    except ValueError as e:
        print(f"Erreur : {e}")
        return False
    except Exception as e:
        print(f"Erreur inattendue : {e}")
        return False
    finally:
        print(f"Tentative de chargement terminee")
#Tests
charger_modele("model.pkl")
charger_modele("model.txt")
charger_modele("iris.pkl")