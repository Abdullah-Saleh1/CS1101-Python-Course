# ==========================================
# Question 1: Cleaning the Feedback String
# ==========================================

# Clean the raw feedback before saving it in a report.

# 1. Remove leading and trailing whitespace.
# 2. Convert the text to lowercase.
# 3. Replace "speaker" with "presenter".
# 4. Remove extra spaces between words.
# 5. Convert the text to title case and display it using an f-string.

raw_feedback = " THE SPEAKER WAS     GREAT   but  THE ROOM WAS COLD " # commnet

cleaned_feedback = raw_feedback.strip().lower().replace("speaker", "presenter")
cleaned_feedback = cleaned_feedback.split()
cleaned_feedback = " ".join(cleaned_feedback)
cleaned_feedback = cleaned_feedback.title()

print(f"cleaned feedback: {cleaned_feedback}")


# ==========================================
# Question 2: Writing, Reading, and Appending Feedback
# ==========================================

# Store the cleaned feedback in a text file and display its contents.

# 1. Create a list called feedback_list with three cleaned messages.
# 2. Write the messages to feedback.txt, one per line.
# 3. Read feedback.txt and print each line.
# 4. Append one more feedback message to the same file.
# 5. Read and print the full updated list.

feedback_list = [
    cleaned_feedback,
    "The Examples Were Clear",
    "Great Session With Great Questions",
]

filename = r"D:\نماذج بايثون\Python code\week7\feedback.txt" # Absolute

with open(filename, "w", encoding="utf-8") as file: 

  for feedback in feedback_list: 
    file.write(f"{feedback}\n")

def print_file(filename): 
  with open(filename, "r", encoding="utf-8") as file: 
    for line in file: 
      print(line.rstrip("\n"))

print_file(filename)

print("\nUpdated feedbacks")
with open(filename, "a", encoding="utf-8") as file: 

  file.write("The Session Was Great")

print_file(filename)



# ==========================================
# Question 3: Handling File Reading Errors
# ==========================================

# Handle expected errors while reading feedback.txt.

# 1. Open and read the file inside a try block.
# 2. Catch FileNotFoundError and print the required message.
# 3. Catch PermissionError and print the required message.
# 4. Use finally to print "Operation completed." after every attempt.

def read_feedback(filename): 
  try: 
    with open(filename, "r", encoding="utf-8") as file: 
      return file.readlines()
  except FileNotFoundError: 
    print("File Not Found.")

  except PermissionError: 
    print("Permission Denied.")
  finally: 
    print("Operation completed")


# ==========================================
# Question 4: Generating the Feedback Summary
# ==========================================

# Count how many saved feedback entries contain "great".

# 1. Open feedback.txt and read all lines using the function from Q3.
# 2. Count the total number of feedback entries.
# 3. Use lower() and in to count entries containing "great".
# 4. Write the summary to summary.txt.
# 5. Display the same summary in the console using f-strings.

lines = read_feedback(filename)

print(lines)

total_feedbacks = len(lines)
great_mentions = 0

for line in lines: 

  if "great" in line.lower(): 
    great_mentions += 1

summary = [
  f"Total Feedbacks: {total_feedbacks}", 
  f"Mentions of Great: {great_mentions}"
]

filename = r"D:\نماذج بايثون\Python code\week7\summary.txt" # Absolute
with open(filename, "w", encoding="utf-8") as file: 

  for line in summary: 
    file.write(f"{line}\n")
  

print(f"The Summary is:\n{summary}")