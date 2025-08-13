# calculator of discount
def calculate_discount(price, discount_percent):
    
    if discount_percent >= 20:
        discounted_price = price - (price * discount_percent / 100)
        return discounted_price, True
    else:
        return price, False

try:
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    if price < 0 or discount_percent < 0:
        print("Price and discount must be non-negative.")
    else:
        final_price, discount_applied = calculate_discount(price, discount_percent)
        if discount_applied:
            print(f"Discount applied. Final price: {final_price:.2f}")
        else:
            print(f"No discount applied. Original price: {final_price:.2f}")
except ValueError:
    print("Please enter valid numeric values.")
