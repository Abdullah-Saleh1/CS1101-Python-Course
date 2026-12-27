# Strings & String Methods
# String Formatting
# Why to use Files ?
# File Handling I/O
# Exception Handling

def print_separator(header=''):
    print('-' * 10 + ' ' + header + ' ' + '-' * 10)


# ----------------------------------------
# Strings => Sequence of characters => Iterables
# - Strings are immutable. You can build and assign a new string.
# - Indexing starts at 0. Negative indices count from the end.
# - Slicing [start:end] includes start and excludes end.
# - Strings Operations: concatination(+), comparison(<, ==, ....), repetition(*)
# ----------------------------------------
print_separator("Strings")

x = 7 # 0111

student1 = "Azoz" # ascii table
student2 = "Abdullah"
student3 = "Mohammed"
student4 = "Abdullah"
student5 = "Ahmed"
student6 = "Abdallah"

print(id(student1))
print(id(student2))
print(id(student3))
print(id(student4))
print(id(student5))
print(id(student6))

print(len(student1))
for letter in student1: 
    print(letter)

student1 = student1 + "!" # 
print(student1)

#         012345
course = "Python"

print(course[1]) # y
print(course[-1]) # n
print(course[2:5])


print("Abdullah" + " " + "Saleh")

name = "Abdullah"
print(name == "abdullah") # Fales, a != A, case-senstive 
print("A" < "C")
print("=" * 15)


# ----------------------------------------
# String Methods
# - strip() => Removes whitespace from both ends.
# - lower(), upper(), title(), capitalize() => Change letter case.
# - replace(old_word, new_word) => Replaces matching text.
# - split(delimeter) => Breaks the text into a list of words.
# - join(list_of_words) => Combines strings using a separator.
# - find(word) => Returns the first matching index, or -1 if missing.
# - in and startswith() => Return True or False.
# ----------------------------------------
print_separator("String Methods")

text = "  Python    IS   TOO       fun    "
text = text.strip().capitalize() # Method Chaning
print(repr(text))

text = text.replace('too', 'very')

print(text)

words = text.split()
print(words)

text = " ".join(words)

print(text)
print(text.find("is")) # 7
print(text.find("test")) # -1

print("is" in text) # True

print(text.startswith("Python"))
print(text.endswith("fun"))


# ----------------------------------------
# String Formatting
# - f-strings => Put variables or expressions inside {}.
# - % and .format() => Fill placeholders with values.
# - :.2f => Show a number with two decimal places.
# ----------------------------------------
print_separator("String Formatting")

score = 4.5

print(f"{name} scored {score}")
print("{} scored {:.2f}".format(name, score))
print("%s scored %.2f" % (name, score))


# Why to use files ? 
print_separator("Why to use files")

# name = input("Enter your name: ")
print(name)

# Ram (Random Access Memory) => Volatile => needs electric to store data(Temproray)
# Hardiks = > Non-Volatile => no need for electric to store data(Premenant)

name = "Abdullah" # Saved in the Hardisk


# ----------------------------------------
# File Handling 
# - File is simple database
# - r => Read an existing file, Error if not found.
# - w => Write to file but clears it first, Create file if not found. # Override
# - a => Append at the end. Creates the file if not found. 
# - with open() => Closes the file when the block exits.
# - write() and writelines() use the newlines you supply.
# ----------------------------------------
print_separator("File Handling")


# Current Working Directory(cwd): D:\نماذج بايثون\Python code\my-notes.txt
filename = "my-notes.txt" # Relative Path
filename = r"D:\نماذج بايثون\Python code\week7\my-notes.txt" # Absolute

file = open(filename, "w", encoding='utf-8')
file.write("1. Read the reading assignemnt\n")
file.close()

with open(filename, "a", encoding="utf-8") as file: 
    file.writelines(["2. Solve the quiz\n", "3. Submit the assignment\n"])


with open(filename, "r", encoding="utf-8")as file: 

    # return 1 single line as string
    print(file.readline())
    print(file.readline())

    # return string
    file.seek(0)
    print(repr(file.read()))

    # return list of lines
    file.seek(0)
    print(file.readlines())

    file.seek(0)
    for line in file: 
        print(line.rstrip("\n"))


# with open("missing.txt", "r", encoding="utf-8") as file: 
#     print('test')

# Block the execution

print("code")
print("code")
print("code")
print("code")

# ----------------------------------------
# Exception Handling
# - try => Run the operation that might fail.
# - except => Handle a specific exception.
# - else => Runs if the try block succeeds.
# - finally => Runs after the attempt, even if an exception occurs.
# - Important Note: Try-Except slow down the program so use it only if needed.
# ----------------------------------------
print_separator("Exception Handling")


try: 
    with open(filename, "r", encoding="utf-8") as file: 
        text = file.readline()   
    
except Exception: 
    print("Erorr Occured")

except FileNotFoundError: 
    print("Erorr Occured")

except PermissionError: 
    print("Erorr Occured")

else: 
    print(text)
finally: 
    print("Operation is Completed")
    print("Logging")


print("code")

# - Important Note: Try-Except slow down the program so use it only if needed.

x = 10
y = int(input("Enter your number: "))

try: 
    print(x / y)

except ZeroDivisionError as e: 
    print(e)

print("code")