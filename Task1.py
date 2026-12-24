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

monthly_sales = defaultdict(float)

for row in data:

    month = row["date"].strftime("%Y-%m")

    monthly_sales[month] += row["money"]


months = sorted(monthly_sales.keys())

sales_values = [
    monthly_sales[month]
    for month in months
]


plt.figure(figsize=(10, 5))

plt.plot(months, sales_values, marker="o")

plt.title("Monthly Coffee Sales Trend")
plt.xlabel("Months")
plt.ylabel("Total Sales")

plt.xticks(rotation=90)
plt.grid(True)

plt.tight_layout()
plt.show()
