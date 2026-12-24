# TASK 01 – First Real Tests

1. Why does the file have to be named `test_*.py` and functions `test_*`?
- Pytest automatically discovers test files starting with `test_` and test functions starting with
`test_`.
Example:
- File: `test_mathutils.py`
- Function: `test_average()`
This helps pytest find and execute test cases automatically.

2. Is 1 prime? Is 2? Is 0?
- 0:Not a prime number.
- 1: Not a prime number.
- 2: Prime number.
A prime number has exactly two factors: 1 and itself. Therefore, 2 is the smallest prime number.

3. What does `pytest -v` show that plain `pytest` does not?
- `pytest -v` means verbose mode.
- It displays the name of each test function along with its result (PASSED or FAILED).
- Plain `pytest` shows a shorter summary, while `pytest -v` provides detailed test results.

## 4. Final Test Results

- Total Tests: 12
- Passed: 12
- Failed: 0
- Errors: 0

- Command Used:
```bash
pytest -v
```
- Result:
```text
12 passed in 0.08s
```

TASK 02 – Look It Up (Simple Answers)
1. What is the difference between a docstring and a # comment? When do you use each?
- Docstring explains the purpose of a module, function, or class.
- Comment (#) explains a specific part of the code.
- Use docstrings for documentation and comments for code explanations.

2. Why write the summary in the imperative ('Return') not the descriptive ('Returns')?
Imperative style describes the action performed by the function. It follows Python documentation conventions.
Example:
- Correct: Return the average of numbers.
- Not preferred: Returns the average of numbers.

3. What is the difference between Google style and NumPy style docstrings?
- Google style uses simple sections like Args: and Returns:.
- NumPy style uses sections like Parameters and Returns with underlined headings.
- Both are used to document Python code.

# Task 03: Look up questions
1. Do type hints stop you from passing the wrong type at runtime? If not, what is the point of them?
- No, type hints do not stop wrong types at runtime. They help developers understand the expected data types and tools like mypy detect type errors.

2. What does Optional[int] mean, and when do you need it?
- `Optional[int]` means a function can return either an integer or None. We use it when a function may return no value.

3. What is the difference between what ruff checks and what mypy checks?
- Ruff checks code style, formatting, and common coding errors.
- Mypy checks type hints and detects type-related errors.

# Task 04: Look up questions
1. What does Black change that Ruff does not, and vice versa?
- Black automatically formats Python code, such as spacing, indentation, and line breaks. Ruff detects coding problems such as unused imports, undefined variables, and other common errors. Ruff can also fix some issues automatically.

2. Why is having one canonical format valuable for a team — beyond looking neat?
- It makes code consistent and easier to read. Team members can understand and maintain each other's code easily. It also reduces unnecessary formatting discussions during code reviews.

3. What kinds of bugs can Ruff catch without running your code?
- Ruff can catch undefined variables, unused imports, undefined names, and some common coding mistakes without executing the program.

# Task 05: Look up questions
