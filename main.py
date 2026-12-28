
from inventory.inventory import Inventory


# Create Inventory Object
inventory = Inventory()


# Main Menu
while True:

    print("\n================================")
    print("   INVENTORY MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Product")
    print("2. Display All Products")
    print("3. Search Product")
    print("4. Update Product Quantity")
    print("5. Remove Product")
    print("6. Exit")

    choice = input("\nEnter your choice: ")


    # Add Product
    if choice == "1":

        try:
            product_id = int(input("Enter Product ID: "))
            product_name = input("Enter Product Name: ")
            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Product Quantity: "))

            product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }

            inventory.add_product(product)

        except ValueError:
            print("Invalid input! Please enter correct values.")


    # Display Products
    elif choice == "2":

        inventory.display_products()


    # Search Product
    elif choice == "3":

        try:
            product_id = int(input("Enter Product ID: "))

            result = inventory.search_product(product_id)

            if result:
                print("\n--- Product Found ---")
                print(result)

            else:
                print("Product Not Found!")

        except ValueError:
            print("Please enter a valid Product ID.")


    # Update Quantity
    elif choice == "4":

        try:
            product_id = int(input("Enter Product ID: "))
            new_quantity = int(input("Enter New Quantity: "))

            inventory.update_quantity(product_id, new_quantity)

        except ValueError:
            print("Please enter valid numeric values.")


    # Remove Product
    elif choice == "5":

        try:
            product_id = int(input("Enter Product ID: "))

            inventory.remove_product(product_id)

        except ValueError:
            print("Please enter a valid Product ID.")


    # Exit
    elif choice == "6":

        print("\nThank you for using Inventory Management System!")
        break


    else:

        print("Invalid choice! Please select 1 to 6.")
