
import pandas as pd

n = int(input())

data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])

df = pd.DataFrame(data, columns=["Category", "Value"])

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing Values Filled:", missing_count)

summary = df.groupby("Category")["Value"].mean().sort_index()

print("Category Averages:")
for category, average in summary.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)
