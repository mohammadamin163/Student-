students = (
    (1, "Ali", 18, "Computer"),
    (2, "Omid", 20, "Programming"),
    (3, "Reza", 19, "Network"),
    (4, "Sara", 17, "IT")
)

print("===== Student Information System =====")

for student in students:
    print("-------------------------")
    print("ID:", student[0])
    print("Name:", student[1])
    print("Age:", student[2])
    print("Field:", student[3])

print("-------------------------")

print("Total Students:", len(students))

print("First Student:", students[0])

print("Student Names:")

for student in students:
    print(student[1])
