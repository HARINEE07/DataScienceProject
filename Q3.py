import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Temperature":[30,31,None,29,32]
}

df = pd.DataFrame(data)

print("Original Data")
print(df)

df.fillna(df.mean(), inplace=True)

print("\nCleaned Data")
print(df)

plt.plot(df["Temperature"])
plt.title("Temperature")
plt.show()