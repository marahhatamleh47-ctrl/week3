LAB_CONSTANTS = ("Nova University", 1, 2024)

print("System Intergrity Check:")
print("University Name:", LAB_CONSTANTS[0])
print("Building Number:", LAB_CONSTANTS[1])
print("Setup Year:", LAB_CONSTANTS[2])


authorized_ids = {123, 447, 789, 321, 667}

authorized_ids.add(505)
authorized_ids.add(123)

print("Authorized IDs:", authorized_ids)

nova_registry = [
    {"name": "Ali", "major": "Software Engineering", "rank": "Junior", "score": 85},
    {"name": "Sara", "major": "AI", "rank": "Senior", "score": 92},
    {"name": "Omar", "major": "Cybersecurity", "rank": "Sophomore", "score": 78}
]

print("Student Registry:")
for student in nova_registry:
    print(student)


new_student = {
    "name": "Lina",
    "major": "Data Science",
    "rank": "Junior",
    "score": 88
}

nova_registry.append(new_student)

print("\nAfter Adding New Student:")
for student in nova_registry:
    print(student)

nova_registry[1]["score"] = 95

print("\nAfter Updating Second Student Score:")
for student in nova_registry:
    print(student)


student_id = int(input("\nEnter Student ID: "))

if student_id in authorized_ids:
    print("Access Granted")
else:
    print("Access Denied")

    