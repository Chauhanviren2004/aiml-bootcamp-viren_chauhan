# def class_average(students, passing=40):
#     total = 0
#     passed = 0

#     for s in students:
#         breakpoint()  # Debug inside the loop
#         total = s["marks"]
#         if s["marks"] > passing:
#             passed += 1

#     average = total / len(students)
#     pass_rate = passed / len(students) * 100

#     breakpoint()  # Inspect final calculations
#     return average, pass_rate


# data = [
#     {"name": "asha", "marks": 88},
#     {"name": "ravi", "marks": 92},
#     {"name": "meera", "marks": 79},
#     {"name": "dev", "marks": 40},
# ]

# avg, rate = class_average(data)

def class_average(students, passing=40):
    total = 0
    passed = 0

    for s in students:
        total += s["marks"]  # Fix 1: Add marks instead of replacing total

        if s["marks"] >= passing:  # Fix 2: Dev with 40 marks must pass
            passed += 1

    average = total / len(students)  # Fix 3: Average uses accumulated total
    pass_rate = passed / len(students) * 100

    return average, pass_rate


data = [
    {"name": "asha", "marks": 88},
    {"name": "ravi", "marks": 92},
    {"name": "meera", "marks": 79},
    {"name": "dev", "marks": 40},
]

avg, rate = class_average(data)
print(f"average: {avg}")
print(f"pass rate: {rate}%")