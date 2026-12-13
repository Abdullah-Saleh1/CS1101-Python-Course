
# Q1: 
# global variable cups_sold = 200
# local variable cups_sold = 250 insdie update_sales()
# print

cups_sold = 200

def update_sales():
    # The local cups_sold shadows the global cups_sold.
    cups_sold = 250

    print("Local cups_sold:", cups_sold)

    if True: 
        cups_sold = 25
        print(cups_sold)

update_sales()

print("Outside:", cups_sold)

# Q2: 
# given a list with number of cups sold per day
# cup price is 5$ 
# using lambda function with map 
# use calculate_reveneu

daily_orders = [120, 150, 180, 90, 200]
price = 5


def calculate_revenue(cups): 
    return cups * price

daily_revenue = list(map(lambda cups: cups * price, daily_orders))

print(daily_revenue)

hightes_sales = max(daily_orders)
print(hightes_sales)

