medicines = [
    {"id": "M101", "name": "Paracetamol", "price": 20, "quantity": 100},
    {"id": "M102", "name": "Amoxicillin", "price": 50, "quantity": 50}
]

def generate_bill():

    customer = input("Enter Customer Name: ")

    count = int(input("Enter number of medicines: "))

    bill = []
    grand_total = 0

    for i in range(count):

        mid = input("Enter Medicine ID: ")
        qty = int(input("Enter Quantity: "))

        for medicine in medicines:

            if medicine["id"] == mid:

                if medicine["quantity"] >= qty:

                    total = medicine["price"] * qty

                    medicine["quantity"] -= qty

                    grand_total += total

                    bill.append({
                        "name": medicine["name"],
                        "qty": qty,
                        "price": medicine["price"],
                        "total": total
                    })

                else:
                    print("Insufficient stock!")

    print("\nCustomer Bill -", customer)
    print("-" * 40)

    for item in bill:

        print(item["name"], item["qty"], item["price"], item["total"])

    print("-" * 40)
    print("Grand Total:", grand_total)

generate_bill()