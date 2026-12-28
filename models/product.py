
class Product:

    def __init__(self, product_id, product_name, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print("\n--- Product Details ---")
        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.product_name}")
        print(f"Price: {self.price}")
        print(f"Quantity: {self.quantity}")

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
        print("Product quantity updated successfully!")


# Creating Product Objects

product1 = Product(101, "Keyboard", 2500, 10)
product2 = Product(102, "Mouse", 1200, 20)

product1.display_product()
product2.display_product()

product1.update_quantity(15)

product1.display_product()
