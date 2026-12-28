
class BinarySearch:

    def search(self, products, target_id):

        # Step 1: Sort products by Product ID
        sorted_products = sorted(
            products,
            key=lambda product: product["product_id"]
        )

        # Step 2: Initialize pointers
        left = 0
        right = len(sorted_products) - 1

        # Step 3: Search
        while left <= right:

            mid = (left + right) // 2

            mid_id = sorted_products[mid]["product_id"]

            if mid_id == target_id:
                return sorted_products[mid]

            elif target_id > mid_id:
                left = mid + 1

            else:
                right = mid - 1

        return None
