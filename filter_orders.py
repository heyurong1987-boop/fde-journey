import csv

count = 0
total = 0

with open("orders.csv", newline="", encoding="utf-8") as f, \
     open("big_orders.csv", "w", newline="", encoding="utf-8") as out:
    reader = csv.DictReader(f)
    writer = csv.DictWriter(out, fieldnames=reader.fieldnames)
    writer.writeheader()

    for row in reader:
        # TODO 1: 把 row["amount"] 转成整数，存进变量 amount
        amount = int(row["amount"])
        # TODO 2: 如果 amount >= 100，把这一行 writer.writerow(row) 写出去
        # TODO 3: 同时 count 加 1，total 加上 amount
        if amount >= 100:
            writer.writerow(row)
            count += 1
            total += amount

print(f"big orders: {count}")
print(f"total amount: {total}")
