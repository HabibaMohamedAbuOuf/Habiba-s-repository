line = "Alice:82,Bob:91,carol:74,dan:91,ellen:59"
pairs = line.split(",")
students = []

for pair in pairs:
    name, grade = pair.split(":")
    grade = int(grade)
    
    # Add the student data to the list::
    students.append((name, grade))

# Count total number of students::
count = len(students)

# Calculate the average grade::
total = 0  
for name, grade in students:
    total += grade
average = total / count

# Find highest grade::
highest_grade = 0  

# Check each grade to find the maximum::
for name, grade in students:
    if grade > highest_grade:
        highest_grade = grade

# List of students with top grade::
top_students = []

# Add students who have the highest grade::
for name, grade in students:
    if grade == highest_grade:
        top_students.append(name)
top_students.sort()

#  List of failing students (grade < 60)::
failing = []

# Add names of students who scored below 60::
for name, grade in students:
    if grade < 60:
        failing.append(name)
failing.sort()


# List of passing students (grade ≥ 60)
passing = []

for name, grade in students:
    if grade >= 60:
        passing.append((name, grade))  # Store (name, grade)


# Sort passing list by grade from highest to lowest
# key=lambda x: x[1] means: sort by grade (the second item)
##key=... tells Python which part of each item to use for sorting::
passing.sort(key=lambda student: student[1], reverse=True)


print("Valid students:", count)
print("Average:", average)
print("Top score:", highest_grade, "->", top_students)
print("Failing:", failing)



# Save passing students to a file
try:
    # Open the file in "write" mode
    with open("passing.txt", "w") as f:
        
        # Write each passing student as "Name:Grade"
        for name, grade in passing:
            f.write(f"{name}:{grade}\n")
    
    # Print confirmation message
    print(f"Saved {len(passing)} passing students to passing.txt")

except:
    # If something goes wrong, show an error
    print("Error saving file")
