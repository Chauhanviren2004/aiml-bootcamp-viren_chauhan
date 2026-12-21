# string and manipulation
# 1)Write a function that takes a sentence and returns it reversed word-by-word (e.g. 'the cat sat' -> 'sat cat the').
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return ' '.join(reversed_words)

print(reverse_words("the cat sat"))  # Output: "sat cat the"

# 2) Write a function that counts how many times each word appears in a sentence (return a dict).
def count_words(sentence):
    words = sentence.split()
    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return word_count
print(count_words("apple banana apple mango banana apple"))

# 3)  Given a list of numbers, use a comprehension to return only the even ones, each doubled.
def even_doubled(nums):
    return [x * 2 for x in nums if x % 2 == 0]
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
print(even_doubled(numbers))

#4) Given a list with duplicates, return the unique items, sorted.
def unique_sorted(lst):
    return sorted(set(lst))
numbers=[4, 2, 5, 2, 3, 4, 1, 5]
print(unique_sorted(numbers))

#5) Write one that checks if a word is a palindrome (reads the same backwards).
def is_palindrome(word):
    return word == word[::-1]
print(is_palindrome("racecar")) 
print(is_palindrome("hello"))   

