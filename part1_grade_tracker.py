# Task 1: Data Parsing & Profile Cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    # Clean name
    name = student["name"].strip().title()
    
    # Convert roll to integer
    roll = int(student["roll"])
    
    # Convert marks string to list of integers
    marks = list(map(int, student["marks_str"].split(", ")))
    
    # Validate name
    is_valid = all(word.isalpha() for word in name.split())
    
    if is_valid:
        print(f"{name} → ✓ Valid name")
    else:
        print(f"{name} → ✗ Invalid name")
    
    # Store cleaned data
    cleaned_student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    cleaned_students.append(cleaned_student)
    
    # Print profile card
    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================\n")

# Find student with roll number 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("Name in UPPERCASE :", student["name"].upper())
        print("Name in lowercase :", student["name"].lower())


# Task 2 — Marks Analysis Using Loops & Conditionals

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# Grade function
def get_grade(mark):
    if 90 <= mark <= 100:
        return "A+"
    elif 80 <= mark <= 89:
        return "A"
    elif 70 <= mark <= 79:
        return "B"
    elif 60 <= mark <= 69:
        return "C"
    else:
        return "F"

# Print subject, marks, grade
print("Subject-wise Performance:")
for i in range(len(subjects)):
    print(f"{subjects[i]} : {marks[i]} → Grade: {get_grade(marks[i])}")

# Total and average
total = sum(marks)
average = round(total / len(marks), 2)

print("\nTotal Marks :", total)
print("Average Marks :", average)

# Highest and lowest
max_marks = max(marks)
min_marks = min(marks)

max_index = marks.index(max_marks)
min_index = marks.index(min_marks)

print(f"Highest Scoring Subject : {subjects[max_index]} ({max_marks})")
print(f"Lowest Scoring Subject  : {subjects[min_index]} ({min_marks})")

# While loop for new entries
new_count = 0

while True:
    subject = input("\nEnter subject name (or type 'done' to stop): ")
    
    if subject.lower() == "done":
        break
    
    mark_input = input("Enter marks (0-100): ")
    
    if not mark_input.isdigit():
        print("Invalid input! Marks must be a number.")
        continue
    
    mark = int(mark_input)
    
    if mark < 0 or mark > 100:
        print("Invalid input! Marks must be between 0 and 100.")
        continue
    
    subjects.append(subject)
    marks.append(mark)
    new_count += 1

# Final output
new_total = sum(marks)
new_average = round(new_total / len(marks), 2)

print("\nNew subjects added:", new_count)
print("Updated Average Marks:", new_average)


Task3  # Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

pass_count = 0
fail_count = 0
averages = []

topper_name = ""
topper_avg = 0

print("Name              | Average | Status")
print("----------------------------------------")

for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    averages.append(avg)
    
    # Pass/Fail
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1
    
    # Track topper
    if avg > topper_avg:
        topper_avg = avg
        topper_name = name
    
    # Print formatted row
    print(f"{name:<18} | {avg:^7} | {status}")

# Class average
class_avg = round(sum(averages) / len(averages), 2)

print("\nSummary:")
print("Passed Students :", pass_count)
print("Failed Students :", fail_count)
print(f"Class Topper    : {topper_name} ({topper_avg})")
print("Class Average   :", class_avg)

Task 4 # String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip whitespace
clean_essay = essay.strip()
print("1. Clean Essay:")
print(clean_essay)

# Step 2: Title Case
title_case = clean_essay.title()
print("\n2. Title Case:")
print(title_case)

# Step 3: Count occurrences of 'python'
count_python = clean_essay.count("python")
print("\n3. Count of 'python':", count_python)

# Step 4: Replace 'python' with 'Python 🐍'
replaced_essay = clean_essay.replace("python", "Python 🐍")
print("\n4. Replaced Essay:")
print(replaced_essay)

# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print("\n5. List of Sentences:")
print(sentences)

# Step 6: Print numbered sentences
print("\n6. Numbered Sentences:")
for i in range(len(sentences)):
    sentence = sentences[i]
    
    # Add period if missing
    if not sentence.endswith("."):
        sentence += "."
    
    print(f"{i+1}. {sentence}")

