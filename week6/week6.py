# Dictionaries & Methods(keys, values, items, copy)
# Nested Dictionary
# Why Search In Dicts is Faster Than Lists ?
# Sets & Operations

def print_separator(header = ''): 
  print('-' * 10 + header + '-' * 10)

# ----------------------------------------
# Dictionary => Js(Object), C#(HashTable), Java(HashMap) => Key value pairs
# - Items accessed with Key not indicies
# - Dictionaries are Mutable
# - Keys must be Unique
# - Keys must be Hashable: string, int, tuple
# - Values can have different data types.
# - Dictionaries preserve insertion order in modern Python.
# ----------------------------------------
print_separator("Dictionaries")

student = ["Abdullah", 20, 3.5, True]

employee = {
  "Name" : "Abdullah", 
  "Age" : 20, 
  "Is_student" : True, 
  "Skills": ["Python", "Java"]
}


# Accessing in dict
# print(employee["Name"])
print(employee.get("Name", "Unkonwn"))

for skill in employee.get("Skills"): 
  print(f"- {skill}")


# Add Update
employee["Salary"] = 100 # Add

employee["Age"] = 22 # Update

# Update if found, insert if not
employee.update({
  "Grade": 98, 
  "Age": 17
})

print(employee)


# Remove => pop(), del(), clear()

# removed_value = employee.pop("Grade") # return value
# print(removed_value)

# del employee["Grade"]

employee.clear()

print(employee)



# Methods(keys, values, items, copy)

student = {
  "name": "Ahmed", 
  "age": 22, 
  "grade": 95
}


print(student.keys())
print(student.values())
print(list(student.items())) # returnes a list of tuples

for key in student.keys(): 
  print(key)

for key in student.values(): 
  print(key)

# Unpacking 

key, value = ('name', 'Ahmed')

for key, value in student.items(): 
  
  print(f"- {key}")
  print(f"- {value}")


copy1 = student # Alias => 2 variables referes to the same dictionary 

copy1["name"] = "Osama"

print(student)
print(copy1)


copy2 = student.copy() # New Dictionary 

copy2["age"] = 40

print(copy2)
print(student)


# Nested Dictionary

employee = {
  "Name" : "Abdullah", 
  "Age" : 20, 
  "Is_student" : True, 
  "Skills": {
    "Python": "90%",
    "Java": "95%", 
    "C#" : "80%"
  }
}

print(employee["Skills"]["Java"])


# Why Search In Dicts is Faster Than Lists ?


# List Search - O(n)

shipments_list = [
    ("SHP101", "Delivered"),
    ("SHP102", "Pending"),
    ("SHP103", "In Transit")
]

"SHP101"

# Unpacking
for shipment_id, status in shipments_list:

    if shipment_id == "SHP101":
        print(status)
        break


# Dictionary Lookup - Average O(1)

shipments_dict = {
    "SHP101": "Delivered",
    "SHP102": "Pending",
    "SHP103": "In Transit"
}

print(shipments_dict["SHP101"])


# ----------------------------------------
# Sets
# - Sets are Mutable
# - Elements must be Unique
# - Elements must be Hashable.
# - Elements is not ordered
# ----------------------------------------
print_separator("Sets")

numbers = {1, 2, 3, 4, 5, 6, 3, 4, 5, 7}

print(numbers)

cities = {"Cario", "Riyadh", "Mecca"}

cities.add("Dammam")

cities.update(["Jeddah", "Dubia"])

cities.remove("Dammam") # Remove, Error if not found
cities.add("Amman")

cities.discard("test") # Remove, Nothing if not found

print(cities)


# ----------------------------------------
# Sets Operations
# - Union ( | ): Combines all unique elements.
# - Intersection ( & ): Returns common elements.
# - Difference ( - ): Returns elements in the first set only.
# - Symmetric Difference ( ^ ): Returns elements in either set, but not both.
# ----------------------------------------

class1 = {"Rayan", "Yazan", "Abdullah"}

class2 = {"Abdulaziz", "Tariq", "Rayan"}

print(class1 | class2)

print(class1 & class2)

print(class1 - class2)

print(class2 - class1)

print(class1 ^ class2)