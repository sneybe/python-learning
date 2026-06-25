from dvc_compare import Dataset

def test_fichier_existant():
    dt = Dataset("iris_v2.csv", "/Users/sambasy/Desktop/python-learn/iris_v2.csv")
    assert dt.nbre_lignes() == 10
def test_fichier_inexistant():
    dt = Dataset("iris_v3.csv", "/Users/sambasy/Desktop/python-learn/iris_v3.csv")
    assert dt.nbre_lignes() == 0
def test_resume_affiche():
    dt = Dataset("iris_v2.csv", "/Users/sambasy/Desktop/python-learn/iris_v2.csv")
    assert dt.df is not None 


#Crée test_dataset.py qui teste la classe Dataset de dvc_compare.py :

#test_fichier_existant() → vérifie que nbre_lignes() retourne 10 pour iris_v2.csv
#test_fichier_inexistant() → vérifie que nbre_lignes() retourne 0 pour un fichier qui n'existe pas
#test_resume_affiche() → vérifie que self.df n't est pas None quand le fichier existe