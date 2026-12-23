Task 1:
# Problem 7: is there something in itertools that flattens? (Search: itertools chain)
from itertools import chain

nested = [[1, 2], [3, 4], [5]]

# Functional version
out = list(chain.from_iterable(nested))

print(out)

# Problem 10: is there something in itertools for running totals? (Search: itertools accumulate)
from itertools import accumulate

nums = [1, 2, 3]

# Functional version
out = list(accumulate(nums))

print(out)

# Problem 5: why does reduce need an import when map and filter do not?
from functools import reduce

nums = [1, 2, 3, 4, 5]

out = reduce(lambda x, y: x * y, nums)

print(out) 

Task 2:
1. Strip punctuation: Use string.punctuation with translate() or use re.findall(r'\w+', text) to extract words.
2. Counter missing word: Counter returns 0 for an unseen word instead of raising KeyError. This makes counting easier. 
   Python 3.14.8 documentation
3. Stopwords: Common words such as "the", "a", "and", and "is". We can get stopword lists from NLTK or spaCy.

Task 3:

# TASK 03 – Combinations with itertools

## 1. Combinations vs Permutations

*Combinations:
- Order does not matter.
- Example: (Asha, Ravi) and (Ravi, Asha) are considered the same pair.
- Used when selecting items.

*Permutations:
- Order matters.
- Example: (Asha, Ravi) and (Ravi, Asha) are considered different pairs.
- Used when arranging items.

Permutations produce more results because different arrangements are counted separately.

## 2. Formula for nCr

Combination formula:

`nCr = n! / (r! * (n-r)!)`

For 5 students selecting 2:

`5C2 = 5! / (2! * 3!)`

`= 120 / 12 = 10`

Python output: **10 pairs**

Permutation formula:

`nPr = n! / (n-r)!`

For 5 students selecting 2:

`5P2 = 5! / 3! = 20`

Python output: **20 ordered pairs**

Both Python outputs match the mathematical formulas.

## 3. itertools Powerset

Powerset generates all possible subsets of a given collection, including:
- Empty subset
- Single-element subsets
- Multiple-element subsets
- Full subset

Python provides a documented powerset recipe using `itertools.chain()` and `itertools.combinations()`.

For 4 features:

`2^4 = 16`

Total possible subsets: **16**

## 4. Practical Applications in AI/ML

Feature selection is used in Machine Learning to select useful features from a dataset.

For example, with four features:
- Age
- Salary
- Experience
- Education

We can generate all possible feature subsets and compare model performance to identify useful features.

## 5. Final Results

| Task | Expected Output |
|---|---:|
| Student combinations | 10 |
| Student permutations | 20 |
| Shirt combinations | 6 |
| Feature subsets | 16 |

# Task 04:
### 1. Why does every regex pattern start with `r""`? What breaks without it?

The `r` before a string means **raw string** in Python. It tells Python to treat backslashes (`\`) as literal characters instead of interpreting them as escape sequences.

Regular expressions use backslashes for special patterns such as:
- `\d` – matches digits.
- `\w` – matches letters, digits and underscores.
- `\s` – matches whitespace.
- `\b` – matches a word boundary.

Without `r`, Python may interpret backslashes as its own escape sequences. For example, `"\n"` becomes a newline character instead of the two characters `\` and `n`.

We can write `"\\d+"` without `r`, but `r"\d+"` is shorter and easier to read.

**Conclusion:** Using raw strings makes regex patterns easier to write, understand and maintain.

### 2. What is the difference between `findall()`, `search()` and `match()`?

| Function | Purpose |
|---|---|
| `re.findall()` | Returns all matching results in a list. |
| `re.search()` | Finds the first match anywhere in the string. |
| `re.match()` | Checks for a match only at the beginning of the string. |

Example:

```python
import re

text = "Python 123 and Java 456"
pattern = r"\d+"

print(re.findall(pattern, text))
# ['123', '456']

print(re.search(pattern, text).group())
# 123

print(re.match(pattern, text))
# None


# Task 05:
### 1. What does maxlen do to a deque when it is full?
`maxlen` sets the maximum size of a deque. When a new item is added to a full deque, the oldest item is automatically removed.
Example: `deque(maxlen=5)` keeps only the last 5 items.

### 2. What do Counter operations -, & and | mean?
- `c1 - c2`: Subtracts word counts and keeps only positive counts.
- `c1 & c2`: Returns common words with minimum counts.
- `c1 | c2`: Returns words with maximum counts.

### 3. When is namedtuple better than a small class? When is it worse?
**Better:** When storing simple, fixed data with named fields. It is easy to create and read.
**Worse:** When we need changeable attributes, custom methods, or complex functionality. A class is better for these situations.

# Task 06:
1. Why re.match() rather than re.search()? Does it matter for this pattern?
- re.match() checks the pattern from the beginning of the string, while re.search() searches anywhere in the string. Here, re.match() is suitable because every log line starts with a timestamp.

2. What does strptime() need to know about your timestamp format?
- strptime() needs the timestamp string and its format. It converts a string into a datetime object.

3. For the bonus: subtracting two datetimes gives you what type? What can you do with it?
- Subtracting two datetime objects gives a timedelta object. We can use it to calculate the time difference in days, seconds, or hours

