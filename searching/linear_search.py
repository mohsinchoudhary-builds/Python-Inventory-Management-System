
class LinearSearch:

    def search(self, products, target_id):

        for product in products:

            if product["product_id"] == target_id:
                return product

        return None
