# Task 01:
1. Puzzle 7: What is the difference between np.sort and np.argsort? Which do you need?
- `np.sort()` returns sorted array values.
- `np.argsort()` returns the indices of sorted values.
- We use `np.sort()` because we need the 5 largest values in descending order.

2. Puzzle 4: Can you assign into a boolean mask?
- Yes, we can assign values using a Boolean mask.
- Example: `arr[mask] = -1`
- It replaces all selected elements with -1.

3. Puzzle 6: What does .sum() on a mask give you?
- In NumPy, True is treated as 1 and False as 0.
- `mask.sum()` counts the number of True values in the mask.
- It is useful for counting elements that satisfy a condition.

# Task 02:
1. Does axis=0 collapse rows or columns?
- `axis=0` collapses rows and gives column-wise results.
- `axis=1` collapses columns and gives row-wise results.
- We can check the result using `.shape`.

2. Why does argmax return a single number for a 2D array? How do you convert it to (row, col)?
- `np.argmax()` returns the flat index of the maximum value.
- It treats the 2D array as a flattened 1D array.
- `np.unravel_index()` converts the flat index into row and column positions.

3. What is the difference between np.vstack, np.hstack, and np.column_stack?
- `np.vstack()` stacks arrays vertically as rows.
- `np.hstack()` stacks arrays horizontally.
- `np.column_stack()` stacks 1D arrays as columns in a 2D array.

# Task 03:
answer for in question 3:
1) NumPy starts to clearly win at around 10,000 elements, and its performance advantage usually increases as the array size grows.
2) For tiny arrays, NumPy can be slower because creating and handling NumPy operations adds overhead, while simple Python loops have very little overhead.
# Look It Up
1. Why must you use `setup=` rather than creating the array inside the timed code?
- Because we want to measure only the operation's execution time, not the time required to create the array. Using `setup=` creates the array before timing starts.

2. Why does a single timing run give unreliable numbers?
- A single timing run can be affected by background processes, CPU load, and other system activities. Running the code multiple times and calculating the average gives more reliable results.

3. At n=1000 NumPy's advantage is small. What fixed cost is NumPy paying regardless of size?
- NumPy pays fixed overhead for function calls, Python-to-NumPy interaction, and dispatching the operation. This overhead exists even for small arrays, so the performance benefit is less noticeable.

# Task 04:
1. State the broadcasting rule in your own words. Which direction are shapes compared from?
- NumPy broadcasting allows arrays with different shapes to work together. Two dimensions are compatible if they are equal or if one of them is 1. Shapes are compared from right to left (last dimension to first dimension).

2. Why does (3,1) + (1,4) give (3,4) rather than an error?
- Because the dimensions are compatible. NumPy expands (3,1) across 4 columns and (1,4) across 3 rows. Therefore, the output shape is (3,4).

3. Does broadcasting actually copy the data in memory?
- No, broadcasting usually does not copy the original array data in memory. NumPy uses a virtual stretching method to perform operations efficiently. However, the resulting operation may create a new output array.

# Task 05:

1. For a greyscale image, what do the two numbers in shape mean? What would a third number mean for a   colour image?
- The two numbers represent the height (rows) and width (columns) of the image. A third number represents the colour channels, usually 3 for Red, Green, and Blue (RGB).

2. What does cmap change, and why does the default look blue-yellow?
- `cmap` means colormap. It changes how numerical values are displayed as colours. The default colormap is usually `viridis`, which uses dark purple, blue, green, and yellow colours.

3. How would you flip an image horizontally instead of vertically?
- We can use `image[:, ::-1]` to flip an image horizontally. It reverses the columns while keeping the rows unchanged.

# Task 06:
1. Why seed the random generator? What breaks in a report if you do not?
- We use a random seed to generate the same random data every time. Without a seed, the dataset changes each time, so the results in the report may also change and become difficult to reproduce.

2. `np.all()` and `np.any()` take an axis argument. What does each answer here?
- `np.all()` returns True only if all values along the specified axis satisfy the condition. `np.any()` returns True if at least one value along the specified axis satisfies the condition. In this task, `np.all(marks < 40, axis=1)` identifies students who failed every exam.

3. Why standardise per exam rather than across the whole dataset?
- We standardise per exam because each exam may have a different difficulty level and average score. It gives every exam a mean of 0 and a standard deviation of 1, making student performance easier to compare across exams.

