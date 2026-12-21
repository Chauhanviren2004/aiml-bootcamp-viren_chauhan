# #Write a script hello.py that prints a welcome message and your name — this is the script you commit in Task
# print("Welcome to AI/ML Internship!")
# print("My name is Viren Chauhan.")
# print("I am learning Python and Artificial Intelligence.")

# # Write classic FizzBuzz for 1 to 100 (Fizz for multiples of 3, Buzz for 5, FizzBuzz for both).
# for i in range(1, 101):
#     if i % 15 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)

# Now a variant: make it FizzBuzzBazz — add 'Bazz' for multiples of 7.
for i in range(1, 101):
    
    if i % 105 == 0:
        print("FizzBuzzBazz")

    elif i % 15 == 0:
        print("FizzBuzz")

    elif i % 21 == 0:
        print("FizzBazz")

    elif i % 35 == 0:
        print("BuzzBazz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    elif i % 7 == 0:
        print("Bazz")

    else:
        print(i)

# Write both a clear, readable version (if/elif) and a compact comprehension version. Compare them.
for i in range(1, 101):
    
    if i % 105 == 0:
        print("FizzBuzzBazz")

    elif i % 15 == 0:
        print("FizzBuzz")

    elif i % 21 == 0:
        print("FizzBazz")

    elif i % 35 == 0:
        print("BuzzBazz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    elif i % 7 == 0:
        print("Bazz")

    else:
        print(i)


#compact comprehension version
result = [
    ("Fizz" if i % 3 == 0 else "") +
    ("Buzz" if i % 5 == 0 else "") +
    ("Bazz" if i % 7 == 0 else "") or str(i)
    for i in range(1, 101)
]

for value in result:
    print(value)

    