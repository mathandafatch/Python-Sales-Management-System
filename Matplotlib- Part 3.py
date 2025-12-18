import matplotlib.pyplot as plt

product_id = [9, 7, 6, 8, 5, 3, 2, 1, 4]
total_sales_value = [5090.55, 801.95, 673.20, 629.90, 577.50, 549.00, 481.30, 420.10, 393.70]

plt.bar(product_id, total_sales_value)
plt.title("Total Sales Value for Each Puppy Product")
plt.xlabel("Product ID")
plt.ylabel("Total Sales Value")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
