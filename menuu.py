menu = {
    1: "Pizza",
    2: "Burger",
    3: "Sandwich",
    4: "Pasta",
    5: "Dosa",
    6: "Tea"
}


orders = []
completed_orders = []
cancelled_orders = []

order_id = 0



def display_menu():

    print("\n========== FOOD MENU ==========")

    for food in menu.values():
        print(food)

    print("===============================")


def place_order():
    global order_id

    display_menu()

    food = input("\nEnter food name: ").strip().title()

    if food not in menu.values():
        print("Invalid food item!")
        return

    order = {
        "id": order_id,
        "food": food
    }

    orders.append(order)

    print("\nOrder placed successfully!")
    print("Order ID:", order_id)
    print("Food:", food)

    order_id += 1



def complete_order():

    if len(orders) > 0:

        completed = orders.pop(0)

        completed_orders.append(completed)

        print("\nCompleted Order:", completed["food"])
        print("Order ID:", completed["id"])

    else:
        print("\nNo pending orders!")



def display_pending():

    print("\n========== PENDING ORDERS ==========")

    if len(orders) > 0:

        for order in orders:
            print("Order ID:", order["id"],
                  "| Food:", order["food"])

    else:
        print("No pending orders.")

    print("Total Pending Orders:", len(orders))



def display_completed():

    print("\n========== COMPLETED ORDERS ==========")

    if len(completed_orders) > 0:

        for order in completed_orders:
            print("Order ID:", order["id"],
                  "| Food:", order["food"])

    else:
        print("No completed orders.")

    print("Total Completed Orders:", len(completed_orders))



def cancel_order():

    try:
        cancel_id = int(input("\nEnter Order ID to cancel: "))

        for order in orders:

            if order["id"] == cancel_id:

                cancelled_orders.append(order)
                orders.remove(order)

                print("Order cancelled successfully!")
                print("Cancelled Food:", order["food"])
                return

        print("Order not found or already completed!")

    except ValueError:
        print("Please enter a valid Order ID!")



def order_summary():

    total_orders = (
        len(orders)
        + len(completed_orders)
        + len(cancelled_orders)
    )

    print("\n========== ORDER SUMMARY ==========")
    print("Total Orders:", total_orders)
    print("Pending Orders:", len(orders))
    print("Completed Orders:", len(completed_orders))
    print("Cancelled Orders:", len(cancelled_orders))
    print("===================================")



while True:

    print("\n====================================")
    print(" COLLEGE CANTEEN ORDER MANAGEMENT")
    print("====================================")

    print("1. Display Food Menu")
    print("2. Place New Order")
    print("3. Complete Next Order")
    print("4. Display Pending Orders")
    print("5. Display Completed Orders")
    print("6. Cancel Order")
    print("7. Order Summary")
    print("8. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        display_menu()

    elif choice == "2":
        place_order()

    elif choice == "3":
        complete_order()

    elif choice == "4":
        display_pending()

    elif choice == "5":
        display_completed()

    elif choice == "6":
        cancel_order()

    elif choice == "7":
        order_summary()

    elif choice == "8":
        print("\nThank you for using Canteen Management System!")
        break

    else:
        print("Invalid choice! Please select from 1 to 8.")