"""
Write a list comprehension to produce a new list containing only the products that are on sale.
"""

products = [["Phone", 340, False], ["PC", 1420.95, True], ["Plant", 24.5, True]]
on_sale_products = [product for product in products if product[2]]
print(f"The {on_sale_products[0][0]} & {on_sale_products[1][0]} products are on sale")