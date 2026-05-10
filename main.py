actual_cost= float(input("Please enter actual product prize:"))
sale_amount= float(input("Please enter sale amount:"))

if (sale_amount > actual_cost):
    amount= sale_amount - actual_cost
    print("total profit = {0}." ,format(amount))
else:
    print("NO PROFIT!!!")