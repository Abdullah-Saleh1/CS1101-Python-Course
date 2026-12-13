# Q1
# Global variable cups_sold = 200
# local variable cups_sold = 250 inside update_sales()
# print cups_sold locally and globally 


cups_sold = 200

def update_sales(): 
  # local cups_sold shadows the global cups_sold
  cups_sold = 250

  print(f"Local cups_sold: {cups_sold}")


update_sales()
print(f"Global cups_sold: {cups_sold}")



# Q2
# daily_orders = [120, 150, 180, 90, 200]
# cups price is 5 
# use lambda function with map to calculate reveneu 
# use bulid-in functions to print the highest sales 

daily_orders = [120, 150, 180, 90, 200]
cup_price = 5

daily_revenue = list(map(lambda cups: cups * cup_price, daily_orders))

print(daily_orders)
print(daily_revenue)

hightes_sales = max(daily_orders)
print(hightes_sales)