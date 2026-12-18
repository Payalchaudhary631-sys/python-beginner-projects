students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Aman", "marks": 45},
    {"name": "Neha", "marks": 76},
    {"name": "Rohit", "marks": 32}
]

total = 0

print("STUDENT DATA ANALYSIS")

for student in students:
    name = student["name"]
    marks = student["marks"]
    total += marks

    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(name, marks, result)

average = total / len(students)

print("Total Students:", len(students))
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", max(s["marks"] for s in students))
print("Lowest Marks:", min(s["marks"] for s in students))
