import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

data = {
    "Customer": ["A", "B", "C"],
    "Product1": [1, 1, 0],
    "Product2": [1, 0, 1],
    "Product3": [0, 1, 1]
}

df = pd.DataFrame(data)

print("Retail Recommendation Dataset")
print(df)

similarity = cosine_similarity(df.iloc[:,1:])

print("\nSimilarity Matrix")
print(similarity)

print("\nWorkflow")
print("1. Define Goal")
print("2. Collect Data")
print("3. Clean Data")
print("4. Train Model")
print("5. Recommend Products")