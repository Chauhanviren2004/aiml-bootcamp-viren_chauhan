# Task 01:
Q1. Why must the x and y arrays be the same length in `ax.plot()`?
- The x and y arrays must have the same length because every x-value needs a corresponding y-value to create a point on the graph. If their lengths are different, Matplotlib raises a `ValueError`.

Q2. When would connecting scatter points with lines be misleading?
- Connecting scatter points with lines can be misleading when data points are independent and have no meaningful order. It may create a false impression of continuity or a trend.
- Example: House size vs house price.

Q3. What does alpha do, and why does it help on a crowded scatter?
- Alpha controls the transparency of plotted points. Its value ranges from 0 to 1.
- `alpha=1`: Fully opaque.
- `alpha=0.5`: 50% transparent.
- `alpha=0`: Fully transparent.
It helps identify overlapping points in crowded scatter plots.

# Task 02:
Q1. What question does a bar chart answer? What question does a histogram answer?
- A bar chart answers questions about comparing values across different categories. A histogram answers questions about the distribution and frequency of numerical data.

Q2. Why do histogram bars touch while bar-chart bars have gaps?
- Histogram bars touch because they represent continuous numerical intervals. Bar-chart bars have gaps because they represent separate categories.

Q3. How does the number of bins change the story the histogram tells?
- A smaller number of bins gives a simple overview of the data distribution. A larger number of bins shows more details but can make the histogram noisy. Choosing the right number of bins helps understand the data clearly.

- Bins Comparison:
- 5 bins: Shows a general overview.
- 30 bins: Shows a balanced distribution.
- 200 bins: Shows more details but may look noisy.

- Conclusion: 30 bins gives a balanced view of the distribution for this dataset.

# Task 03:
Q1. Why is axes a 2D array for a 2×2 grid but a 1D array for a 1×3?
- For a 2×2 grid, axes is a 2D array because it has rows and columns. For a 1×3 grid, axes is a 1D array because it has only one row with three columns.

Q2. What exactly does tight_layout adjust?
- `plt.tight_layout()` automatically adjusts the spacing between subplots to prevent overlapping titles, labels, and other chart elements.

Q3. What is the difference between ax.set_title and fig.suptitle?
- `ax.set_title()` sets the title of an individual subplot, while `fig.suptitle()` sets the main title for the entire figure.

# Task 04:
Q1. List the flaws in the terrible chart.
- No chart title.
- No X-axis label.
- No Y-axis label.
- No legend.
- Clashing colours.
- No gridlines.
- Misleading Y-axis starting at 100 instead of 0.

Q2. Which flaw was the most misleading, and why?
- The most misleading flaw was the Y-axis starting at 100 instead of 0. It makes small differences between values look much larger than they actually are.

Q3. Why is misleading worse than ugly?
- An ugly chart may look unattractive, but a misleading chart gives incorrect information to the reader. It can lead to wrong decisions.

Q4. Why should a bar chart's Y-axis start at zero?
- A bar chart's Y-axis should start at zero because the length of each bar represents its value. Starting at zero provides an honest comparison between categories.

Q5. What is the single most important thing a chart must have to be usable?
- A chart must communicate data clearly and accurately. Proper titles, axis labels, and an honest scale help readers understand the information.

# Task 05 – Choose the Right Plot
*a. How has our monthly revenue changed over the past two years?*
- Plot: Line Plot
- Reason: A line plot shows changes and trends over time.

*b. Is there a relationship between a house's size and its price?*
- Plot: Scatter Plot
- Reason: A scatter plot shows the relationship between two numerical variables.

*c. How are exam scores distributed across the class?*
- Plot: Histogram
- Reason: A histogram shows the distribution and frequency of exam scores.

*d. Which of our five products sells the most?*
- Plot: Bar Chart
- Reason: A bar chart compares sales values across different products.

*e. How do the salary distributions compare across four departments?*
- Plot: Box Plot
- Reason: A box plot compares the median, spread, and outliers across multiple departments.

*f. What proportion of our users are on each of three subscription tiers?*
- Plot: Pie Chart
- Reason: A pie chart shows the proportion of each category as part of the whole.

# Additional Questions

Q1. For (e), why might a box plot beat four separate histograms?
- A box plot makes it easier to compare the median, spread, and outliers of four departments in one chart.

Q2. For (f), why might a bar chart be clearer than a pie chart?
- A bar chart makes it easier to compare values accurately, especially when the proportions are similar.

Q3. Which of these six is most likely to be drawn wrong by a beginner, and what's the wrong choice?
- Question (e) is likely to be drawn incorrectly by beginners. They may use a bar chart instead of a box plot, confusing category comparisons with distribution comparisons.

# Task 06:
Q1. Does your figure answer one clear question, or is it a random pile of charts?
- My figure answers one clear question about how study hours and attendance affect students' exam performance. Each graph shows different information about student performance.

Q2. If you removed all the titles and labels, would anyone understand it?
- No, titles and labels are important because they explain what the graph represents. They help readers understand the X-axis, Y-axis, and data clearly.

Q3. What is the single takeaway you want the reader to leave with? Does the figure make it obvious?
- Students who study more and have better attendance generally get higher exam scores. The graphs make this relationship easy to understand.
