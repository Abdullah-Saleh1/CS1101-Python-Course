# What is Functions ? 
# When to use functions ? 
# Parameters and Arguments
# Return Keyword
# Variable Scope => Local, Global & Shadowing
# Built-in Functions: min(), max(), sum(), len(), print(), input(), map()
# lambda Functions with map()


# 1. Give a block of code a name 
# 2. Reuse the block of code by calling the name of the function
# 3. Organize the code into smaller pieces to apply divide and conquer concept
# 4. Maintain the code easily

def print_header(): 
  print("=======================")
  print("=== Student Report ====")
  print("=======================")

# call, invoke, execute
print_header()
print("Abdullah", 20, 3.5)

print_header()
print("Ali", 30, 4.0)

print_header()
print("Ahmed", 22, 3.6)

# Parameters and Arguments

#                                  Default Arguemtn
def print_header_with_name(name = "Student"): # Paramters
  print("=======================")
  print(f"=== {name} Report ====")
  print("=======================")

name = "Abdullah"

print_header_with_name(name) # Arguments
print("Abdullah", 20, 3.5)

print_header_with_name("Ali") # Arguments
print("Ali", 30, 4.0)

print_header_with_name() # Arguments
print("Ahmed", 22, 3.6)

def add(x, y): 
  print(x + y)

add(50, 100)


# Return Keyword
# - Return a value from the function to caller 
# - Termintate the function

def print_separator(): 
  print("-----------------------------------------------")

print_separator()
def calculate_price(price, quntity): 
  total = price * quntity
  return total


def print_total(total): 

  if total < 0: 
    print("Invalid price.")

  print("~~~~~~~~~~~~~~~~~~")
  print(f"Total Price is: {total}")
  print("~~~~~~~~~~~~~~~~~~")

total = calculate_price(70, 3)
print(total)

print_total(50)


# Variable Scope => Local, Global & Shadowing
print_separator()

age = 25 # global variables
test = 2

def print_age(): 
  age = 17 # local variables

  print(age)
  print(test)

  if True: 
    print(test)

print_age()



# Built-in Functions: min(), max(), sum(), len(), print(), input(), map()
print_separator()

names = ["Abdullah", "Azoz", "Osama", "Yazan"]
numbers = [10, 20, 70, -15, 100]

name = "Ahmed Osama"

print(min(numbers))
print(max(numbers))
print(sum(numbers))
print(len(name)) # length

average = sum(numbers) / len(numbers)

print(average)

# lambda Functions with map()
print_separator()


my_list = [1, 2, 3, 4, 5]


doubled_list = list(map(lambda x: x * 2, my_list))

print(my_list)
print(doubled_list)