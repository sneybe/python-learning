import pandas as pd
import requests

df = pd.read_csv("iris_v2.csv")
url = "http://localhost:5001/predict"

print("=== Prédictions ===")
correct = 0

for index, row in df.iterrows():
    inputs = [[
        row['sepal_length'],
        row['sepal_width'],
        row['petal_length'],
        row['petal_width']
    ]]
    
    response = requests.post(url, json={"inputs": inputs})
    result = response.json()
    
    reel = int(row['species'])
    predit = result['prediction']
    
    if reel == predit:
        correct += 1
        status = "✅"
    else:
        status = "❌"
    
    print(f"{status} Ligne {index} → "
          f"Réel: {reel} | Prédit: {predit} | {result['classe']}")

accuracy = correct / len(df)
print(f"\n🎯 Accuracy : {correct}/{len(df)} = {accuracy:.2%}")