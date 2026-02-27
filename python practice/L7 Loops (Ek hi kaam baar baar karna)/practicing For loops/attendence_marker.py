students = ["Ashar", "Ali", "Ahsan", "Hassan", "Hussain"]
attendance = ["Ashar", "Ali", "Hassan"]
students.sort()
present_count = 0

for student in students:
    
    if student in attendance:
        print(f"{student} is present")
        present_count += 1
    else:
        print(f"{student} is absent")
print("-" * 30)
print(f"total students present: {present_count}" f" out of {len(students)}")
print(f"total students absent: {len(students) - present_count}" f" out of {len(students)}")


    
