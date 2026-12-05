
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    product, category, quantity, price = input().split()
    data.append([
        product,
        category,
        int(quantity),
        float(price)
    ])

df = pd.DataFrame(
    data,
    columns=["Product", "Category", "Quantity", "Price"]
)

df["Revenue"] = df["Quantity"] * df["Price"]

print(f"Total Revenue: {df['Revenue'].sum():.2f}")

product_revenue = df.groupby("Product")["Revenue"].sum()

product_revenue = product_revenue.sort_values(
    ascending=False
)

highest_product = sorted(
    product_revenue[product_revenue == product_revenue.max()].index
)[0]

print("Highest Revenue Product:", highest_product)

category_report = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_index()
    .reset_index()
)

print("Category-wise Revenue:")

for _, row in category_report.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

category_report.to_csv("category_report.csv", index=False)

plt.figure()
sns.barplot(
    data=category_report,
    x="Category",
    y="Revenue"
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.savefig("category_sales.png")
plt.close()
