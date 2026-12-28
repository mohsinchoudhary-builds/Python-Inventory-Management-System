
from storage.file_handler import FileHandler


class Inventory:

    def __init__(self):

        self.file_handler = FileHandler()

        # Load existing products from TXT file
        self.products = self.file_handler.load_products()

    # Add Product
    def add_product(self, product):

        for existing in self.products:

            if existing["product_id"] == product["product_id"]:
                print("Product ID already exists!")
                return

        self.products.append(product)

        self.file_handler.save_products(self.products)

        print("Product added successfully!")

    # Remove Product
    def remove_product(self, product_id):

        for product in self.products:

            if product["product_id"] == product_id:

                self.products.remove(product)

                self.file_handler.save_products(self.products)

                print("Product removed successfully!")
                return

        print("Product not found!")

    # Display Products
    def display_products(self):

        if not self.products:
            print("Inventory is empty!")
            return

        print("\n--- Inventory Products ---")

        for product in self.products:
            print(product)

    # Search Product
    def search_product(self, product_id):

        for product in self.products:

            if product["product_id"] == product_id:
                return product

        return None

    # Update Quantity
    def update_quantity(self, product_id, new_quantity):

        for product in self.products:

            if product["product_id"] == product_id:

                product["quantity"] = new_quantity

                self.file_handler.save_products(self.products)

                print("Quantity updated successfully!")
                return

        print("Product not found!")
