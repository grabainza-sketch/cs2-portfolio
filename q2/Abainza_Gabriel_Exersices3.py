# Problem 1: Science Club Supply Organizer
print("Science Club Supply Organizer")

# 1. Create a list named supplies
supplies = ["Glue", "Scissors", "Paper"]

# 2. Display the original list
print("Original Supplies:")
print(supplies)

# 3. Use append() to add "Tape" to the list
supplies.append("Tape")
print("After Adding Tape:")
print(supplies)

# 4. Use insert() to add "Markers" at index 1
supplies.insert(1, "Markers")
print("After Inserting Markers:")
print(supplies)

# 5. Use remove() to remove "Glue" from the list
supplies.remove("Glue")

# 6. Display the updated list
print("After Removing Glue:")
print(supplies)

# 7. Display the total number of remaining supplies using len()
print("Total Supplies:", len(supplies))


print("\n" + "-" * 35 + "\n")


# Problem 2: Classroom Attendance Counter
print("Classroom Attendance Counter")

# 1. Create a list named attendance using the provided data
attendance = [
    "Present", "Absent", "Present",
    "Present", "Absent", "Present"
]

# 2. Use a for loop to display each attendance record, numbered from Student 1 onward
for i in range(len(attendance)):
    print(f"Student {i + 1}: {attendance[i]}")

# 3. Use count() to determine how many students are present
present_count = attendance.count("Present")

# 4. Use count() to determine how many students are absent
absent_count = attendance.count("Absent")

# 5. Use len() to determine the total number of students
total_students = len(attendance)

# 6. Display the attendance summary
print("\nAttendance Summary")
print("Total Students:", total_students)
print("Present:", present_count)
print("Absent:", absent_count)
