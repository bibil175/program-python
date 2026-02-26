price = float(input("Enter the item price: "))

if price >= 100000:
    discount = 0.10 * price 
else:
    discount = 0

total_payment = price - discount

print("Total payment:", total_payment)