medicines = []
suppliers = []
sales = []

def add_medicine():

    mid = input("Enter Medicine ID: ")
    name = input("Enter Medicine Name: ")
    price = int(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    expiry = input("Enter Expiry Date: ")

    medicine = {
        "id": mid,
        "name": name,
        "price": price,
        "quantity": quantity,
        "expiry": expiry
    }

    medicines.append(medicine)

    print("Medicine added successfully!")

def search_medicine():

    name = input("Enter Medicine Name: ")

    for medicine in medicines:

        if medicine["name"].lower() == name.lower():

            print("\nMedicine Found:")
            print(medicine)
            return

    print("Medicine not found!")

def update_medicine():

    mid = input("Enter Medicine ID: ")

    for medicine in medicines:

        if medicine["id"] == mid:

            price = input("Enter new price: ")
            quantity = input("Enter new quantity: ")
            expiry = input("Enter new expiry date: ")

            if price:
                medicine["price"] = int(price)

            if quantity:
                medicine["quantity"] = int(quantity)

            if expiry:
                medicine["expiry"] = expiry

            print("Medicine updated successfully!")
            return

    print("Medicine not found!")

def add_supplier():

    sid = input("Enter Supplier ID: ")
    name = input("Enter Supplier Name: ")
    contact = input("Enter Contact Number: ")
    company = input("Enter Company Name: ")

    supplier = {
        "id": sid,
        "name": name,
        "contact": contact,
        "company": company
    }

    suppliers.append(supplier)

    print("Supplier added successfully!")

def total_sale():

    mid = input("Enter Medicine ID: ")
    qty = int(input("Enter Quantity Sold: "))

    for medicine in medicines:

        if medicine["id"] == mid:

            if medicine["quantity"] >= qty:

                total = medicine["price"] * qty

                medicine["quantity"] -= qty

                sales.append(total)

                print("Sale recorded successfully!")
                print("Total Sale Value:", total)

                return

            else:
                print("Not enough stock!")
                return

    print("Medicine not found!")

while True:

    print("\n===== Pharmacy Inventory System =====")
    print("1. Add Medicine")
    print("2. Search Medicine")
    print("3. Update Medicine")
    print("4. Add Supplier")
    print("5. Calculate Total Sale")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_medicine()

    elif choice == "2":
        search_medicine()

    elif choice == "3":
        update_medicine()

    elif choice == "4":
        add_supplier()

    elif choice == "5":
        total_sale()

    elif choice == "6":
        print("Exiting Pharmacy Inventory System")
        break

    else:
        print("Invalid choice!")