import pandas as pd

data = {
    'item': ['T-Shirt', 'Dress', 'Jeans', 'Shirt', 'Jacket'],
    'size': ['M', 'S', 'L', 'M', 'L'],
    'brand': [8, 9, 7, 8, 9],
    'price': [25, 65, 45, 35, 85]
}

df = pd.DataFrame(data)
print("✅ DATA READY!")
print(df)
df.to_csv('prices.csv', index=False)

