# for loop => in operator & Range
# while loop 
# When to use ? 
# nested loop 
# break, continue, pass
# discussion


name = "Omar" # string

for letter in name: # letter = "r"
  print(letter)

# iterations => so we need iterable 

names = ["Abdullah", "Yazan", "Rayan", "Ahmed"]

for name in names: # name = "Yazan"
  print(name)

# ----------------------------

# range(start, end(not included))
print(list(range(7, 15))) # 15 - 7 = 8

# range(start = 0, end(not included))
print(list(range(5))) # 5 - 0 = 5

# range(start, end(not included), steps)
print(list(range(4, 21, 2))) # (21 - 4) = 17 / 2 = 9


# for i in range(1, 21): 
#   print("Abdullah")

# For used when number of iterations i known

# age = int(input("Please Enter you age: "))

# while age < 0: # True => iteration
#   age = int(input("Please Enter A Valid Age: "))

# print(age)

# While used when number of iterations is Unknown



for name in ["Mohammed", "Osama"]: 
  print(name)

  for letter in name: 
    print(f"  {letter}")


# break, contineu, pass
for i in range(1, 11): 

  
  if i == 7 or i == 3: 
    pass

  print(i)


