pricePerOne = 35.0
discount = 60

quantity = int(input("Enter the quantity of items you want to purchase: "))

while (quantity > 0):
    if quantity >= 10:
        print("You need to buy 10 buns at max to get a discount of", discount,"%.")
        quantity = int(input("Please enter a new quantity of items: "))
    else:
        totalPrice = pricePerOne * quantity
        totalPriceWithDiscount = totalPrice - (totalPrice * discount / 100)

        print("\n")
        print("total to pay: ", quantity, "*", round(pricePerOne, 2), " SEK", " = ", round(totalPrice,2), " SEK")
        print("discount: -", round(totalPrice * discount / 100, 2), " SEK")
        print("to pay: ", round(totalPriceWithDiscount, 2), " SEK")
        break