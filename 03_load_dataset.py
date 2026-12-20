import pandas as pd

df = pd.read_csv("customer_reviews.csv")

print("Dataset loaded successfully!")

print(df.head())

print("Dataset shape:", df.shape)
