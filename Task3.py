import matplotlib.pyplot as plt
import csv
from datetime import datetime
from collections import defaultdict

data = []

with open("coffee_sales.csv", "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:

        data.append({
            "date": datetime.strptime(
                row["date"], "%Y-%m-%d"
            ),

            "datetime": datetime.strptime(
                row["datetime"], "%Y-%m-%d %H:%M:%S.%f"
            ),

            "cash_type": row["cash_type"],
            "money": float(row["money"]),
            "coffee_name": row["coffee_name"]
        })
coffee_sales = defaultdict(float)

for row in data:

    coffee_sales[row["coffee_name"]] += row["money"]


coffee_names = list(coffee_sales.keys())

sales_values = list(coffee_sales.values())


# 3A. Vertical Bar Plot

plt.figure(figsize=(10, 5))

plt.bar(coffee_names, sales_values)

plt.title("Coffee Product-wise Sales")
plt.xlabel("Coffee Products")
plt.ylabel("Total Sales")

plt.xticks(rotation=90)

plt.tight_layout()
plt.show()


# 3B. Horizontal Bar Plot

plt.figure(figsize=(10, 5))

plt.barh(coffee_names, sales_values)

plt.title("Coffee Product-wise Sales")
plt.xlabel("Total Sales")
plt.ylabel("Coffee Products")

plt.tight_layout()
plt.show()

