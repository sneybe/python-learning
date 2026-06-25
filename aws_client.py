import boto3

# Créer un client S3
s3 = boto3.client('s3', region_name='ca-central-1')

# Lister les buckets
print("=== Buckets S3 ===")
response = s3.list_buckets()
for bucket in response['Buckets']:
    print(f"✅ {bucket['Name']}")

print("─" * 40)

# Lister les fichiers dans notre bucket
print("=== Fichiers dans mlops-samba-artifacts ===")
response = s3.list_objects_v2(
    Bucket='mlops-samba-artifacts'
)

if 'Contents' in response:
    for obj in response['Contents']:
        print(f"📄 {obj['Key']} ({obj['Size']} bytes)")
else:
    print("Bucket vide !")

    #Crée sagemaker_check.py qui :

##Crée un client boto3 pour SageMaker (boto3.client('sagemaker', region_name='ca-central-1'))
#Liste tous les endpoints existants avec list_endpoints()
#Pour chaque endpoint, affiche son nom et son statut
#Si aucun endpoint n'existe, affiche "Aucun endpoint actif"



#Indice : list_endpoints() retourne un dictionnaire avec une clé 'Endpoints' qui contient une liste. Chaque élément a une clé 'EndpointName' et 'EndpointStatus'.

#Essaie de l'écrire toi-même ! 🚀

import boto3

sageMaker = (boto3.client('sagemaker', region_name='ca-central-1'))
rep = sageMaker.list_endpoints()
if rep['Endpoints']:
 for end in rep['Endpoints']:
    print(f" {end['EndpointName']} ({end['EndpointStatus']})")
else: print("Endpoint vide")


def verifier_endpoint():
   sageMaker = (boto3.client('sagemaker', region_name='ca-central-1'))
   try:
      rep = sageMaker.list_endpoints()
   except Exception as e: 
       print(f"Erreur : {e}")
   if rep['Endpoints']:
     for end in rep['Endpoints']:
      nom= end['EndpointName'] 
      status = end['EndpointStatus']
      if status == "InService":
        print(f"{nom} est actif et facture")
      else:
        print(f"{nom} est statut: {status}")
  
   else: print("Endpoint vide")

verifier_endpoint() 