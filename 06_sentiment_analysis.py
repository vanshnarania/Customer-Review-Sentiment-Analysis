
import pandas as pd
from transformers import pipeline

# Step 1: Load dataset
df = pd.read_csv("customer_reviews.csv")

print("Dataset loaded successfully!")

# Step 2: Check review column
if "review" not in df.columns:
    raise ValueError("CSV must contain a 'review' column")

# Step 3: Remove missing reviews
df = df.dropna(subset=["review"])

# Step 4: Load Hugging Face model
print("Loading AI model...")

sentiment_model = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Model loaded successfully!")

# Step 5: Extract reviews
reviews = df["review"].astype(str).tolist()

# Step 6: Perform sentiment analysis
print("Analyzing customer reviews...")

results = sentiment_model(
    reviews,
    truncation=True
)

# Step 7: Store predictions
df["sentiment"] = [
    result["label"] for result in results
]

df["confidence"] = [
    result["score"] for result in results
]

# Step 8: Display results
print("\nCustomer Sentiment Results:")

print(df.to_string(index=False))

print("\nAnalysis completed successfully!")
