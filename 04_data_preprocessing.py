import pandas as pd

df = pd.read_csv("customer_reviews.csv")

# Remove missing reviews
df = df.dropna(subset=["review"])

# Remove duplicate reviews
df = df.drop_duplicates(subset=["review"])

# Convert reviews into strings
df["review"] = df["review"].astype(str)

# Reset index
df = df.reset_index(drop=True)

print("Data preprocessing completed!")

print(df)
