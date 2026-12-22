# Task 1:
1. What happens when you write Student("Asha", 12)?
- Python creates a Student object and automatically calls the __init__() method to initialize its attributes.

2. What happens if you delete self from a method signature?
- Python gives a TypeError because it automatically passes the current object as the first argument.

3. Why does self.marks = [] belong in __init__ and not at class level?
- Because every student needs a separate marks list. If we define it at class level, all students share the same list.

# Task 2:
1. What is the actual difference between __str__ and __repr__? Who is each one for?
- __str__ is for users. It displays a readable description of an object.
- __repr__ is for developers. It displays a detailed representation useful for debugging.
2. Why does printing a list not use __str__ on the items?

Because Python uses __repr__() for each item inside a list to show a clear representation of the objects.

3. Find two other dunder methods you could add to Student.
- __len__() – Returns the number of marks.
- __eq__() – Compares two Student objects.

# Task 3:
1. What does super() actually do? What breaks if you forget to call it?
- super() calls methods from the parent class. If we forget to call super().__init__(), the parent's attributes may not be initialized, such as name.

2. What is composition over inheritance? Why do experienced developers say this?
- Composition means using an object of another class instead of inheriting from it. It provides more flexibility and makes code easier to maintain.

3. What is method overriding? What happens to the parent's version?
- Method overriding means defining a method in a child class with the same name as the parent class method. The child class method is used when called on the child object. The parent's method still exists and can be called using super().

# Task 4:
1. What exception does a finished iterator raise? Why does a normal for loop never show it to you?
- A finished iterator raises StopIteration. A normal for loop automatically handles this exception and stops the loop.

2. What is the difference between an iterable and an iterator?
- Iterable: An object that can return an iterator, such as a list or tuple.
- Iterator: An object that gives values one by one using next().
3. Is a file object an iterator? Test it.
- Yes, a file object is an iterator. It reads the file line by line using next().

# Task 5:
1. What does yield do that return does not?

return sends a result and ends the function. yield returns values one by one and pauses the function. It continues from where it stopped when requested again.

2. Why does looping over a generator twice give you nothing the second time?

Because a generator produces values only once. After the first loop, all values are consumed, so the second loop returns nothing.

3. Compare sys.getsizeof() on your list vs your generator.

A list stores all values in memory, while a generator produces values one by one. Therefore, a generator usually uses less memory.

# Task 6:
1. What does the with statement actually guarantee? What is a context manager?

The with statement automatically closes a file after use, even if an error occurs. A context manager manages resources such as files.

2. What is the difference between read(), readline() and readlines()?
- read() – Reads the entire file as a string.
- readline() – Reads one line at a time.
- readlines() – Reads all lines and returns them as a list.
3. Why should you never parse CSV by splitting on commas? Find a value that breaks it.

Because CSV values can contain commas inside quotation marks. Splitting by commas will incorrectly separate those values.
Example:
Name,City
Viren,"Ahmedabad, Gujarat"

Using split(",") incorrectly separates Ahmedabad and Gujarat into two values. The csv module handles this correctly.
# TASK 07 
1. What does activating an environment actually change?
- Activating a virtual environment changes the PATH variable so that Python and pip use the virtual environment instead of the system Python. It also shows `(.venv)` in the terminal.

2. Why commit requirements.txt but never the .venv folder?
- We commit `requirements.txt` because it contains the required packages and their versions. We do not commit `.venv` because it contains large, machine-specific files and can be recreated on another computer.

3. What is the difference between pip freeze and manually listing your packages?

- `pip freeze` automatically lists all installed packages with their exact versions. Manually listing packages means writing the required packages and versions ourselves.

# Task 8:
1. What do n, s, c, p, l and q do in pdb?
- n – Execute the next line.
- s – Step into a function.
- c – Continue execution.
- p – Print variable value.
- l – List source code.
- q – Quit the debugger.
2. What is the difference between n (next) and s (step)?
- n executes the next line without entering a function.
- s enters a function and executes it line by line.
3. Does your editor have a built-in debugger? Find it. Set a breakpoint by clicking the gutter.

Yes, VS Code has a built-in debugger with the Python Debugger extension.

Steps:
1. Open the Python file in VS Code.
2. Click the left gutter beside a line number.
3. A red dot appears (breakpoint).
4. Press F5 to start debugging.
5. Use F10 to go to the next line and F11 to step into a function.

As this conversation gets longer, ChatGPT m
