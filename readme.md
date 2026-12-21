Task 1:
What problem does a virtual environment actually solve?-->Answer: A virtual environment keeps project packages separate. It prevents conflicts between different Python projects.

# What's the difference between conda and pip? When would you use each? --> Answer: 1) Conda: Manages Python environments and packages.2) Pip: Installs Python packages. 

# Why pin a specific Python version (3.11) rather than just 'latest'? --> Answer: Pinning a specific Python version such as Python 3.11 ensures compatibility and consistency across different development environments. It prevents unexpected issues caused by changes in newer versions and makes projects easier to maintain and reproduce.
# Using a specific Python version ensures compatibility and consistency. It prevents errors caused by changes in newer Python versions.

Task 2:
# Questions:
# 1) Q1. What does an IDE like VS Code give you over a plain text editor?
# Answer: VS Code provides code suggestions, error detection, debugging, and extensions. It makes coding easier and faster.
# Q2. What is Jupyter actually doing when you run a cell?
# Answer: Jupyter sends the code to a Python kernel, executes it, and displays the output below the cell.
# Q3. Why does Git ask for your name and email up front?
# Answer:Git uses your name and email to identify the author of each commit.
## Comparison

The if/elif version is easy to read, understand, and debug. It is more suitable for beginners and makes the code easier to maintain. The comprehension version is shorter and more compact, but it can be slightly difficult to understand. Both versions produce the same output. I would prefer the if/elif version to maintain in six months because it is more readable, simple, and easier to modify.

##
Which version would you rather maintain in six months?
## My Comparison

I prefer the if/elif version because:

1. It is easy to read.
2. It is easy to understand.
3. It is easy to debug.
4. It is easy to maintain.

The comprehension version is shorter and more compact,
but the if/elif version is more readable.

## Conclusion

I would rather maintain the if/elif version
in six months because readable code is easier
to understand and modify.

Task 3:
## Research Questions

1. When is a clever one-liner worth it?

A one-liner is useful when it makes the code shorter and easy to understand. If it makes the code difficult to read or debug, using multiple lines is better. Readability is more important than writing fewer lines.

2. How would you extend FizzBuzz to a fourth rule cleanly?

We can use a dictionary to store divisors and their corresponding words. A loop can check each condition and build the output. This makes the code easy to extend without writing a long if/elif chain.

3. What does i % 3 == 0 actually test?

The modulo operator (%) returns the remainder after division. The expression i % 3 == 0 checks whether a number is completely divisible by 3 without any remainder.

Task:4
Q1. What does word[::-1] do, and why?

word[::-1] reverses a string using Python slicing. It starts from the end and moves backwards with a step of -1.

Q2. How does a dict make word-counting easier than a list?

A dictionary stores each word as a key and its count as a value. It makes searching and updating word counts easier and faster than managing counts manually in a list.

Q3. When would you reach for a set in these problems?

I would use a set when I want to remove duplicate values and keep only unique items. A set is useful when duplicate elements are not required.

Task 6:
1. Why return a dict rather than four separate values here?

Returning a dictionary allows us to store multiple related values in one place using meaningful keys like min, max, mean, and count. It makes the output easy to read, access, maintain, and extend.

2. What specific error should safe_divide catch, and why not catch everything?

The safe_divide() function should catch ZeroDivisionError because it occurs when we divide a number by zero.

We should not catch every exception because it can hide unexpected errors and make debugging difficult. Catching specific exceptions makes the code safer and easier to maintain.

3. How do type hints and docstrings help the next person (including future you)?

Type Hints: Explain what type of input a function expects and what type of output it returns.

Docstrings: Explain the purpose and functionality of a function.

They improve code readability, maintainability, collaboration, and debugging.