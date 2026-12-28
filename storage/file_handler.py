
class FileHandler:

    FILE_NAME = "storage/products.txt"

    def save_products(self, products):

        with open(self.FILE_NAME, "w") as file:

            for product in products:

                if isinstance(product, dict):
                    product_id = product["product_id"]
                    product_name = product["product_name"]
                    price = product["price"]
                    quantity = product["quantity"]

                else:
                    product_id = product.product_id
                    product_name = product.product_name
                    price = product.price
                    quantity = product.quantity

                file.write(
                    f"{product_id},"
                    f"{product_name},"
                    f"{price},"
                    f"{quantity}\n"
                )

        print("Products saved successfully!")

    def load_products(self):

        products = []

        try:
            with open(self.FILE_NAME, "r") as file:

                for line in file:
                    data = line.strip().split(",")

                    if len(data) == 4:

                        products.append({
                            "product_id": int(data[0]),
                            "product_name": data[1],
                            "price": float(data[2]),
                            "quantity": int(data[3])
                        })

        except FileNotFoundError:
            print("Product file not found!")

        return products
