
from monitoringmlops import Monitoring

def test_ajout_modele():
    ml = Monitoring("Test")
    ml.verifier_modele("ML1", 0.92)
    assert len(ml.historique) == 1
def  test_accuracy_invalide():
     ml = Monitoring("Test")
     ml.verifier_modele("Ml1", 1.5)
     assert ml.historique == []
def test_meilleur_modele():
    ml = Monitoring("Test")
    ml.verifier_modele("ML", 0.75)
    ml.verifier_modele("ML1", 0.92)
    meilleur = ml.meilleur_modele()
    assert meilleur["accuracy"] == 0.92