
# Q1:

students = ["Alice", "Ben", "Chloe", "David"] 

for student in students: 
  print(student)


# Q2: 
# ask for grade
# if grade is "done" => stop 
# if grade is number => print it

grade = input("Enter a grade or done: ")

while grade != "done": 
  print(f"Recorded Grade is: {grade}")

  grade = input("Enter a grade or done: ")

print("Grade entry is finished.")


# # Q3:
# # use break to stop 
# # use continue to skip invalid grades


while True: 
  
  grade = input("Enter a grade or done: ")

  if grade == "done": 
    break

  if int(grade) < 0:
    print("Invalid grade. Skipped") 
    continue
  
  print(f"Recorded Grade is: {grade}")

print("Grade entry is finished.")


# Q4: 

classes = [   ["Alice", "Ben"], ["Chloe", "David"]  ]

class_number = 1

for classrome in classes: 
  print(f"Class: {class_number}")

  for student in classrome: 
    print(f"  {student}")

  class_number += 1


# class1
# Alice
# Ben
# class2 
# Chloe 
# Daivd

