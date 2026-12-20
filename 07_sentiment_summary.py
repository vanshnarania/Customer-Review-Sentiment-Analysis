import pandas as pd

df = pd.read_csv("sentiment_analysis_results.csv")

# Count sentiments
sentiment_counts = df["sentiment"].value_counts()

print("Sentiment Counts:")
print(sentiment_counts)

# Calculate percentages
sentiment_percentage = (
    df["sentiment"].value_counts(normalize=True) * 100
)

print("\nSentiment Percentages:")
print(sentiment_percentage)
