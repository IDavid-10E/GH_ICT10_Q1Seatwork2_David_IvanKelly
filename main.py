from pyscript import display

restaurant_name = "The Fireplace" # String

owner_name = "Ivan David" # String

year_established = 2011 # Integer

popular_item_price = 510.00 # Float

has_delivery = False # Boolean

product_names = [ # List
    "Steak Pesto",
    "Ribeye Steak",
    "Caprese Caesar Salad",
    "Lime Juice",
    "Perrier Sparkling Water",
    "Zero Sugar Fudge Brownie"
]

business_hours = "11:00 AM - 10:00 PM" # String

menu_prices = [510, 1100, 220, 96, 45, 140] # Float

common_allergens = ["Nuts", "Dairy", "Fish"] # List
tax_rate = 0.08 # Float

# String
display(f"{restaurant_name}", target="restaurant")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_established}", target="year")

# String
for product, price in zip(product_names, menu_prices):
    display(f"<tr><td>{product}</td><td>₱{price:.2f}</td></tr>", target="menu")

# String
display(f"Open: {business_hours}", target="hours")
delivery_text = "Delivery Available" if has_delivery else "Dine-in Available"
display(delivery_text, target="delivery")

# String
display(f"Common Allergens: {', '.join(common_allergens)}", target="allergens")
display(f"Tax Rate: {tax_rate * 100:.0f}%", target="tax")
