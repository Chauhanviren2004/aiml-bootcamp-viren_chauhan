# Create a list
numbers = [1, 2, 3]

# Get an iterator
it = iter(numbers)

# Call next() four times
print("Manual Iterator:")
print(next(it))
print(next(it))
print(next(it))

# Fourth call raises StopIteration
try:
    print(next(it))
except StopIteration:
    print("StopIteration error occurred")

# Using for loop
print("\nFor Loop Output:")
for x in [1, 2, 3]:
    print(x)

# Reproduce for loop using iterator
print("\nWhile Loop Output:")
it = iter([1, 2, 3])

while True:
    try:
        x = next(it)
        print(x)
    except StopIteration:
        break
