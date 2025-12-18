import matplotlib.pyplot as plt

year_month = ["2022-09","2022-10","2022-11","2022-12","2023-01","2023-02","2023-03","2023-04","2023-05","2023-06","2023-07","2023-08","2023-09","2023-10","2023-11","2023-12","2024-01","2024-02","2024-03","2024-04","2024-05","2024-06","2024-07","2024-08","2024-09","2024-10","2024-11","2024-12","2025-01","2025-02","2025-03","2025-04","2025-05","2025-06","2025-07","2025-08","2025-09"]

monthly_sales_values = [35.75, 0, 28.60, 0, 21.45, 35.75, 28.60, 57.20, 21.45, 57.20, 42.90, 35.75, 64.35, 50.05, 0, 7.15, 0, 0, 28.60, 0, 35.75, 28.60, 50.05, 42.90, 28.60, 92.95, 35.75, 28.60, 0, 28.60, 0, 7.15, 35.75, 21.45, 64.35, 100.10, 28.60]

number_of_sales = [2, 0, 1, 0, 1, 1, 1, 2, 1, 2, 2, 1, 3, 2, 0, 1, 0, 0, 1, 0, 1, 1, 2, 2, 1, 4, 1, 1, 0, 2, 0, 1, 2, 2, 3, 4, 1]

plt.plot(year_month, monthly_sales_values, 'go-', label='Sales Value')
plt.plot(year_month, number_of_sales, 'b*--', label='Number of Sales')
plt.title("Monthly Sales Value and Number of Sales for Product ID 7-Dog Collar")
plt.xlabel("Month")
plt.ylabel("Value")
plt.legend(loc='best')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
