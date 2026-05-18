medicines = [
    {"id": "M101", "name": "Paracetamol", "price": 20, "quantity": 100},
    {"id": "M103", "name": "Cough Syrup", "price": 80, "quantity": 40}
]

def generate_bill():

    customer = input("Enter Customer Name: ")

    count = int(input("Enter number of medicines: "))

    bill = []

    subtotal = 0

    for i in range(count):

        mid = input("Enter Medicine ID: ")
        qty = int(input("Enter Quantity: "))

        for medicine in medicines:

            if medicine["id"] == mid:

                total = medicine["price"] * qty

                subtotal += total

                medicine["quantity"] -= qty

                bill.append({
                    "name": medicine["name"],
                    "qty": qty,
                    "price": medicine["price"],
                    "total": total
                })

    discount = 0

    choice = input("Do you want discount? (yes/no): ")

    if choice.lower() == "yes":

        dtype = input("Enter discount type (percent/flat): ")
        value = float(input("Enter discount value: "))

        if dtype == "percent":
            discount = subtotal * value / 100

        else:
            discount = value

    grand_total = subtotal - discount

    print("\nCustomer Bill -", customer)

    print("-" * 50)

    print("Medicine\tQty\tPrice\tTotal")

    for item in bill:

        print(f"{item['name']}\t{item['qty']}\t₹{item['price']}\t₹{item['total']}")

    print("-" * 50)

    print("Sub Total: ₹", subtotal)
    print("Discount: ₹", discount)
    print("Grand Total: ₹", grand_total)

generate_bill()