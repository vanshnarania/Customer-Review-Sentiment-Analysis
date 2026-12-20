import pandas as pd

df = pd.read_csv("customer_reviews.csv")

from transformers import pipeline

sentiment_model = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

results = sentiment_model(
    df["review"].tolist(),
    truncation=True
)

df["sentiment"] = [
    result["label"] for result in results
]

df["confidence"] = [
    result["score"] for result in results
]

df.to_csv(
    "sentiment_analysis_results.csv",
    index=False
)

print("Final results saved successfully!")

