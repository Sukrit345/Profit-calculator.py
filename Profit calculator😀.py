sale_amount = float(input("Enter the sale amount: "))
cost_price = float(input("Enter the cost price: "))
if sale_amount > cost_price:
    profit = sale_amount - cost_price
    print("Total profit is: {0}".format(profit))
else:
    print("No profit is made.")