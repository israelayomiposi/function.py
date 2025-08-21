import random

def calculate_discount(price, discount_percent):
    """Calculate the final price after applying discount if >= 20%."""
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Use random values
price = random.randint(100, 1000)  # random price between 100 and 1000
discount_percent = random.randint(5, 50)  # random discount between 5% and 50%

print(f"Original Price: {price}")
print(f"Discount: {discount_percent}%")

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print(f"The final price after applying the discount is: {final_price:.2f}")
else:
    print(f"No discount applied. The price remains: {final_price:.2f}")
