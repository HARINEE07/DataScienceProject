import pandas as pd

data = {
    "Transaction":[1,2,3,4],
    "Amount":[100,7000,200,9000]
}

df = pd.DataFrame(data)

print(df)

fraud = df[df["Amount"]>5000]

print("\nFraud Transactions")
print(fraud)

print("\nFramework")
print("Data Warehouse")
print("Data Mining")
print("Real-time Detection")