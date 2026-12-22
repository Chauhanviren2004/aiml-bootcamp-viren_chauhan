
# Generate a text file with 500,000 lines

with open("big.txt", "w") as f:
    for i in range(500000):
        f.write(f"This is line {i + 1} Python programming\n")

print("File created successfully!")


# Read file and count lines
line_count = 0
word_count = 0

with open("big.txt", "r") as f:
    for line in f:
        line_count += 1

        if "Python" in line:
            word_count += 1

print("Total lines:", line_count)
print("Lines containing Python:", word_count)

import csv

# Create CSV file
with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])

    for i in range(10):
        writer.writerow([f"Student{i+1}", 80 + i])

# Read CSV file
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

import json

# Create JSON file
data = [
    {"name": "Viren", "marks": 85},
    {"name": "Rahul", "marks": 90}
]

with open("students.json", "w") as f:
    json.dump(data, f)

# Read JSON file
with open("students.json", "r") as f:
    students = json.load(f)

print(students)

# Why is this better than f.read().split()?
# Because it reads one line at a time instead of loading the entire file into memory. It is more memory efficient for large files
