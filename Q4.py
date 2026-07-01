import pandas as pd

data = {
    "Marks":[40,50,60,70,80,90]
}

df = pd.DataFrame(data)

print(df)

print("\nMean =", df["Marks"].mean())
print("Median =", df["Marks"].median())
print("Mode =")
print(df["Marks"].mode())
print("Standard Deviation =", df["Marks"].std())