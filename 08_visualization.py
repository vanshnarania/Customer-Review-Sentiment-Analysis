import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sentiment_analysis_results.csv")

# Bar chart
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="sentiment",
    hue="sentiment",
    palette="Set2",
    legend=False
)

plt.title("Customer Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.tight_layout()
plt.savefig("sentiment_bar_chart.png")

plt.show()

# Pie chart
sentiment_counts = df["sentiment"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    sentiment_counts,
    labels=sentiment_counts.index,
    autopct="%1.1f%%"
)

plt.title("Customer Sentiment Distribution")

plt.savefig("sentiment_pie_chart.png")

plt.show()
