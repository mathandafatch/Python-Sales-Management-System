# Search and Manipulation of Sales and Product Record

import csv

def read_products(filename):
    product_list = []
    with open("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/puppy.csv",
              "rt", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)
        for record in reader:
            product_list.append(record)
    return product_list

def read_sales(filename):
    sales_list = []
    with open("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/sales.csv",
              "rt", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)
        for record in reader:
            sales_list.append(record)
    return sales_list

def show_products(product_list):
    print("ID", "Name", "Price", "Stock")
    for p in product_list:
        print(p["id"], p["name"], p["price"], p["stock"])
    print("Total products:", len(product_list))

def show_sales_count(sales_list):
    print("Total sales records:", len(sales_list))

def search_by_date(sales_list):
    print("Search Sales by Date")
    search_date = input("Enter date:")
    total = 0
    for sale in sales_list:
        sale_date = sale["date"]
        sale_time = sale["time"]
        sale_id = sale["id"]
        sale_qty = sale["quantity"]
        sale_pay = sale["payment"]
        if sale_date == search_date:
            print(sale_date, sale_time, sale_id, sale_qty, sale_pay)
            total = total + 1
    print("Records found:", total)

def search_by_name(sales_list, product_list):
    print("Search Sales by Product Name")
    name_input = input("Enter full product name: ")
    total = 0
    for sale in sales_list:
        sale_id = sale["id"]
        sale_date = sale["date"]
        sale_time = sale["time"]
        sale_qty = sale["quantity"]
        sale_pay = sale["payment"]
        for prod in product_list:
            product_id = prod["id"]
            product_name = prod["name"]
            if product_id == sale_id and product_name == name_input:
                print(sale_date, sale_time, sale_id, product_name, sale_qty, sale_pay)
                total = total + 1
    print("Records found:", total)

def search_by_name_and_date(sales_list, product_list):
    print("Search Sales by Product Name and Date")
    name_input = input("Enter full product name: ")
    search_date = input("Enter date: ")
    total = 0
    for sale in sales_list:
        sale_id = sale["id"]
        sale_date = sale["date"]
        sale_time = sale["time"]
        sale_quantity = sale["quantity"]
        sale_payment = sale["payment"]
        if sale_date == search_date:
            for prod in product_list:
                product_id = prod["id"]
                product_name = prod["name"]
                if product_id == sale_id and product_name == name_input:
                    print(sale_date, sale_time, sale_id, product_name, sale_quantity, sale_payment)
                    total = total + 1
    print("Records found:", total)

def update_product(product_list):
    print("View Product Price or Stock")
    pid = input("Enter product id to view: ")
    for prod in product_list:
        product_id = prod["id"]
        if product_id == pid:
            current_price = prod["price"]
            current_stock = prod["stock"]
            print("Current Price:", current_price)
            print("Current Stock:", current_stock)

def write_products(filename, product_list):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        fieldnames = ["id","name","price","stock"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for prod in product_list:
            writer.writerow(prod)

def write_sales(filename, sales_list):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        fieldnames = ["date","time","id","quantity","payment"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for sale in sales_list:
            writer.writerow(sale)

def main():
    product_list = read_products("puppy.csv")
    sales_list = read_sales("sales.csv")

    option = ""
    while option != "7":
        print("All For My Puppy Sales System - Q2")
        print("1. View Products")
        print("2. Show Sales Count")
        print("3. Search Sales by Date")
        print("4. Search Sales by Product Name")
        print("5. Search Sales by Product Name and Date")
        print("6. View Product Price and Stock")
        print("7. Save and Exit")
        option = input("Enter option: ")

        if option == "1":
            show_products(product_list)
        elif option == "2":
            show_sales_count(sales_list)
        elif option == "3":
            search_by_date(sales_list)
        elif option == "4":
            search_by_name(sales_list, product_list)
        elif option == "5":
            search_by_name_and_date(sales_list, product_list)
        elif option == "6":
            update_product(product_list)
        elif option == "7":
            write_products("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/puppy.csv", product_list)
            write_sales("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/sales.csv", sales_list)
            print("Files saved successfully")
        else:
            print("Invalid option")

main()
