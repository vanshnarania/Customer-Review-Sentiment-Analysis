
import pandas as pd

data = {
    "review": [
        "This product is amazing and excellent!",
        "Very poor quality. I am disappointed.",
        "I love this product. Highly recommended!",
        "Worst product I have ever purchased.",
        "The delivery was fast and product is good.",
        "Not worth the money.",
        "The product is okay.",
        "Excellent customer service!",
        "I am not happy with this purchase.",
        "Amazing experience. I will buy again!",
        "The package arrived yesterday.",
        "Product quality is average."
    ]
}

df = pd.DataFrame(data)

df.to_csv("customer_reviews.csv", index=False)

print("Dataset created successfully!")
print(df)
