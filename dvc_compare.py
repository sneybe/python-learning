import pandas as pd
class Dataset:
  
  def __init__(self, nom, chemin_csv):
      self.nom = nom
      self.chemin_csv = chemin_csv
      try:
       self.df= pd.read_csv(chemin_csv)
      except FileNotFoundError:
          print(f"Erreur : fichier {chemin_csv} introuvable")
          self.df = None

  def nbre_lignes(self):
      if self.df is None:
          return 0
      return len(self.df)
      
    
 
  def resume(self):
      print(f"nom dataset : {self.nom} et a {self.nbre_lignes()} lignes ")

db = Dataset("iris_v2.csv", "/Users/sambasy/Desktop/python-learn/iris_v2.csv")
db.nbre_lignes()
db.resume()
      
db2 = Dataset("iris_v3.csv", "/Users/sambasy/Desktop/python-learn/iris_v3.csv")
db2.nbre_lignes()
db2.resume()