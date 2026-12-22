# def fib_list(n):
#     out=[]
#     a, b = 0, 1
#     for _ in range(n):
#         out.append(a)
#         a, b = b, a + b
#     return out
# fib_list(100)

# Normal function: returns a list
def fib_list(n):
    a, b = 0, 1
    result = []

    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result


# Generator function: uses yield
def fib_gen(n):
    a, b = 0, 1

    for _ in range(n):
        print("About to yield:", a)
        yield a
        a, b = b, a + b


# First 10 Fibonacci numbers using list
list_result = fib_list(10)
print("List:", list_result)

# First 10 Fibonacci numbers using generator
gen_result = fib_gen(10)
print("Generator output:", list(gen_result))

# Check return types
print("List type:", type(list_result))
print("Generator type:", type(fib_gen(10)))


# Loop over the same generator twice
my_gen = fib_gen(5)

print("First loop:")
for num in my_gen:
    print(num)

print("Second loop:")
for num in my_gen:
    print(num)

# The second loop prints nothing because
# the generator is already exhausted.
