# List => [], index starts with 0, built-in functions
# Slicing => lists & strings
# Tupls
# Packing & Unpacking
# Mutable Vs Immutable

def print_separator(header = ''): 
  print('-' * 10 + header + '-' * 10)

# ----------------------------------------
# List
# ----------------------------------------
print_separator('Lists')

#               0           1         2         3        4
#               -5           -4         -3         -2        -1
students = ["Abdullah", "Mohammed", "Yazan", "Rayan", "Ahmed"]


# print(students[-2])

# append(value) => update from the list
# remove(value) => remove from the list, Error if not found
# pop(index = -1) => removes last element , return removed value
# sort() => simple sort
# reverse() => reverse the current list
# len() => returns the length of the list
# in value => returns boolean weather value exists or not

students = ["Abdullah", "Mohammed", "Yazan", "Rayan", "Ahmed"]

print(students)

returned_value = "Abdullah" in students
print(returned_value)

print(students)

students[1] = "Ali"

print(students)


# ----------------------------------------
# Slicing
# [start : end(not included) : steps]
# ----------------------------------------
print_separator('Slicing')

grades = [85, 64, 97, 82, 88, 77]

grades.sort()

print(grades)

print(grades[1:3])
print(grades[:4])
print(grades[-3:-1])

numbers = list(range(1, 11))
print(numbers)

odds = numbers[::2]
evens = numbers[1::2]

print(odds)
print(evens)


name = "Azoz"

print(name[:2])


# ----------------------------------------
# Tuples
# Packing & Unpacking
# Immutable => Cannot append, remove, change
# ----------------------------------------
print_separator('Tuples')

student = ("Abdullah", 20, 3.5, 2) # Packing

print(student)
print(student[1])

# student[2] = 4 # TypeError: 'tuple' object does not support item assignment

coordinates = (24.7136, 46.6392) # Packing

image_dimentions = (1920, 1080) # Packing

name, age, gpa, term = student # Unpacking 


# RGB => Red, Green, Blue
color = (145, 90, 21) # Packing
red, green, blue = color # Unpacking 

def calculate_discount(price, discount): 

  discount_amount = price * discount # 30
  final_price = price - discount_amount # 170

  return final_price, discount_amount # Packing


final_price, discount_amount = calculate_discount(200, 0.15)

print(final_price, discount_amount)



# ----------------------------------------
# Mutable Vs Immutable
# ----------------------------------------
print_separator('Mutable Vs Immutable')

# name
# value
# address

# ls = [1, 2, 3, 4, 5]

# print(id(ls))

# ls.append(15)
# ls.remove(2)

# print(id(ls))

# tuple1 = (1, 2, 3, 4, 5)

# print(id(tuple1))

# tuple1 = tuple1 + (6, 7)

# print(tuple1)

# print(id(tuple1))



import time 


start_list = time.perf_counter()
ls = [1, 2, 3]

for i in range(4, 20000): 
  ls.append(i)
list_time = time.perf_counter() - start_list


start_tuple = time.perf_counter()
tp = (1, 2, 3)

for i in range(4, 20000): 
  tp = tp + (i,)
tuple_time = time.perf_counter() - start_tuple


print(f"List Time: {list_time}")
print(f"Tuple Time: {tuple_time}")


# Another Example 
# string is also Immutable so 
# so you can use lists which is Mutable then tranform the list to string using join()

name = "a"


start_string = time.perf_counter()
for i in range(1000000): 
  name += str(i)
string_time = time.perf_counter() - start_string


name = ["a"]

start_string_list = time.perf_counter()
for i in range(1000000): 
  name.append(str(i))
name = "".join(name)
string_list_time = time.perf_counter() - start_string_list

print(f"string Time: {string_time}")
print(f"string list Time: {string_list_time}")