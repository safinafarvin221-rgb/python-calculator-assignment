name = input("Enter student name: ")

mark1 = int(input("Enter mark 1: "))
mark2 = int(input("Enter mark 2: "))
mark3 = int(input("Enter mark 3: "))

# Calculate total
total = mark1 + mark2 + mark3

# Calculate percentage
percentage = (total / 300) * 100

# Grade logic
if percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F"

# Output
print("\n", name)
print("Total:", total, "/300")
print("Percentage:", percentage, "%")
print("Grade:", grade)