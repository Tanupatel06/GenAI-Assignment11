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
        
        
hours = [
    row["datetime"].hour
    for row in data
]

amounts = [
    row["money"]
    for row in data
]


plt.figure(figsize=(9, 5))

plt.scatter(hours, amounts)

plt.title("Transaction Time vs Sales Amount")
plt.xlabel("Transaction Hour")
plt.ylabel("Sales Amount")

plt.xticks(range(24))
plt.grid(True)

plt.tight_layout()
plt.show()

