# Sales Management System

import csv

def read_products(filename):
    with open("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/puppy.csv",
              "rt", newline='', encoding='utf-8-sig') as csvfile:
        reader = csv.DictReader(csvfile)
        products = []
        for row in reader:
            products.append(row)
    return products

def read_sales(filename):
    with open("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/sales.csv",
              "rt", newline='', encoding='utf-8-sig') as csvfile:
        reader = csv.DictReader(csvfile)
        sales = []
        for row in reader:
            sales.append(row)
    return sales

def show_products(products):
    print("ID", "Name", "Price", "Stock")
    for p in products:
        print(p["id"], p["name"], p["price"], p["stock"])

def add_sale(products, sales):
    print("Enter new sale record")
    date = input("Enter the date: ")
    time = input("Enter the time: ")
    pid = input("Enter the product id: ")
    quantity = input("Enter the quantity: ")
    payment = input("Enter the payment: ")

    found = False
    for p in products:
        if p["id"] == pid:
            found = True
            break
    if not found:
        print("Product not found")

def write_products(filename, products):
    with open(filename, "w", newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames = ["id","name","price","stock"])
        writer.writeheader()
        for p in products:
            writer.writerow(p)

def write_sales(filename, sales):
    with open(filename, "w", newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames = ["date","time","id","quantity","payment"])
        writer.writeheader()
        for s in sales:
            writer.writerow(s)

def main():
    products = read_products("puppy.csv")
    sales = read_sales("sales.csv")

    while True:
        print("All For My Puppy Sales System")
        print("1. View Products")
        print("2. Record Sale")
        print("3. Save and Exit")
        option = input("Enter option: ")

        if option == "1":
            show_products(products)
        elif option == "2":
            add_sale(products, sales)
        elif option == "3":
            write_products("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/puppy.csv", products)
            write_sales("C:/Users/Dell Latitude 3301/Desktop/ICT582 Major Assignment/sales.csv", sales)
            print("Files saved successfully")
            break
        else:
            print("Invalid option")

main()

