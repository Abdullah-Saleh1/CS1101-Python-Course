# Comparison & Logical Operators
# If, else, else if 
# Nested If
# Assignment 


# > < >= <=  == !=
# Returns boolean => true, false

# and or not

# print(5 > 3)
# print(10 >= 10)
# print(10 < 80)
# print(7 > 10)
# print(10 == 11)
# print(50 != 70)

# #       true and  fales
# print(5 > 3 and not 10 >= 7)

name = "Abdullah"
grade = 60
is_passed = grade > 80
is_suspended = False


print(name)
print(grade)
print(is_passed)


if is_passed: 
  print("Congrats")
  print("Congrats")
  print("Congrats")
else: 
  print("See you next term")

print("------------- End -----------")




if not is_suspended: 
  if grade >= 90: 
    print("A+")
  elif grade >= 80: 
    print("A")
  elif grade >= 70: 
    print("B")
  else: 
    print("C")
else: 
  print("Your Account Is suspended.")