# ==========================================
# Question 1: Managing Available Books (List)
# ==========================================
# Use append, remove, sort to the given List


books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]

books.append("Python")
books.append("Java")

print(f"Books After adding 2 books: {books}")

books.remove("1984")
print(f"Books After Remove 1 book: {books}")


books.sort()
print(f"Books After sotring: {books}")


# ==========================================
# Question 2: Borrower Personal Details (Tuple)
# ==========================================
# Make a tuple for borrower details
# Try to change person details
# Print length of the tuple
# display each element using loop

borrower = ("John Doe", "B1023", "2025-10-15")

# borrower[0] = "Jane Doe" # TypeError: 'tuple' object does not support item assignment

print(len(borrower))

print(f"{borrower[0]} Details")
for field in borrower:
  print(f"- {field}")


# ==========================================
# Question 3: Book Info Packing & Unpacking
# ==========================================
# Unpacing title, author, and publication year into book_info
# Print the variables

book_info = ("The Alchemist", "Paulo Coelho", 1988) # Packing

title, author, publication_year = book_info

print("Unpacking details")
print(f"- {title}")
print(f"- {author}")
print(f"- {publication_year}")


# ==========================================
# Question 4: Weekly Borrowing Statistics (Indexing & Slicing)
# ==========================================
# 1. Extract records from week 2 to week 5
# 2. Replace week 1 (index 0) borrowed count with 20 using indexing
# 3. Print the lists

#                      1   2   3   4 5
borrowed_books = [23, 19, 31, 27, 22, 30, 25]


print(f"Original borrowed books: {borrowed_books}")

week_2_to_5 = borrowed_books[1:5]

borrowed_books[0] = 20

print(f"Sliced Records: {week_2_to_5}")
print(f"Updated weekly borrowed books: {borrowed_books}")



