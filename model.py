class ModeleMl:

    #contructeur - appele quqnd on cree un objet
    def  __init__(self, nom, version):
         self.nom = nom
         self.version = version
         self.accuray = 0.0
         self.deploy = False
    
    # Methode --action que le modele peut faire
    def entrainer(self, accuray):
         self.accuray = accuray
         print(f"Modele {self.nom} entraine -> accuray: {self.accuray}")

    def deployer(self):
         if self.accuray >= 0.90:
              self.deploy = True
              print(f"Modele {self.nom} deploye !")
         else:
              print(f"Accuray trop basse : {self.accuray}")
    
    def status(self):
         return {
              "nom" : self.nom,
              "version": self.version,
              "accuray": self.accuray,
              "deploye": self.deploy
         }
    # Creer des objets
iris = ModeleMl("iris-model", "1.0.0")
llm =  ModeleMl("llm-api", "2.0.0")
    
iris.entrainer(1.0)
iris.deployer()
print(iris.status())

llm.entrainer(0.75)
llm.deployer()
print(llm.status())
