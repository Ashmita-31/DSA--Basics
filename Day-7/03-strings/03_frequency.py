# ============================================================
# File: 03_frequency.py
# Topic: Count frequency of each character
# ============================================================

def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

print(char_frequency("programming"))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain character frequency counting using dictionary.
Use the code in 03_frequency.py.

Also cover:
1. Why is dictionary perfect for this problem?
2. How to find the character with highest frequency?
3. How to find the first non-repeating character?
4. Time and space complexity
5. 4 problems that use frequency counting
"""

*******************************************************************************************************************************************************************************************************************
*******************************************************************************************************************************************************************************************************************
Topic: Character Frequency Counting Using Dictionary in Python

 1. Explain Character Frequency Counting Using Dictionary
Character frequency counting means finding how many times each character appears in a given string.
In Python, we can use a **Dictionary** to store each character as a key and its frequency as a value.

### Python Code

```python
def char_frequency(s):
    freq = {}

    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    return freq


print(char_frequency("programming"))
```

**Output:**

```text
{'p': 1, 'r': 2, 'o': 1, 'g': 2, 'a': 1, 'm': 2, 'i': 1, 'n': 1}
```
Explanation:
1. Create an empty dictionary called `freq`.
2. Traverse each character in the string using a `for` loop.
3. Check whether the character already exists in the dictionary.
4. If it exists, increase its count by 1.
5. Otherwise, add the character to the dictionary with a value of 1.
6. Return the dictionary containing all character frequencies.

### Dry Run

**Input:**

```python
s = "programming"
```

| Character | Frequency |
|---|---:|
| p | 1 |
| r | 2 |
| o | 1 |
| g | 2 |
| a | 1 |
| m | 2 |
| i | 1 |
| n | 1 |

**Final Result:** Each character and its frequency are stored in the dictionary.
*******************************************************************************************************************************************************************************************************************
 2. Why Is Dictionary Perfect for This Problem?
A dictionary is suitable for character frequency counting because:

1. It stores data in key-value pairs.
2. Each character can be used as a unique key.
3. We can easily update the frequency of a character.
4. Searching and updating dictionary values take O(1) average time.
5. It makes the program simple and efficient.

**Example:**

```python
freq = {}

freq['a'] = 1
freq['a'] += 1

print(freq)
```

**Output:**

```text
{'a': 2}
```
*******************************************************************************************************************************************************************************************************************
3. How to Find the Character with Highest Frequency?
We can use the `max()` function with the dictionary's `get()` method to find the character that appears most frequently.

### Python Code

```python
def highest_frequency(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    highest = max(freq, key=freq.get)

    return highest, freq[highest]


result = highest_frequency("programming")

print("Character:", result[0])
print("Frequency:", result[1])
```

**Output:**

```text
Character: r
Frequency: 2
```
Note: If multiple characters have the same highest frequency, this code returns the first one encountered.
*******************************************************************************************************************************************************************************************************************
4. How to Find the First Non-Repeating Character?
A non-repeating character is a character that appears only once in a string.
We can use a dictionary to count the frequency of each character and then traverse the string again to find the first character with frequency 1.

### Python Code

```python
def first_non_repeating(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating("programming"))
print(first_non_repeating("aabbcc"))
```

**Output:**

```text
p
None
```

Explanation:
1. Create an empty dictionary.
2. Count the frequency of every character.
3. Traverse the string again.
4. Check whether the character frequency is equal to 1.
5. Return the first character that appears only once.
6. If no such character exists, return `None`.
*******************************************************************************************************************************************************************************************************************
5. Time and Space Complexity

###Character Frequency Counting

**Time Complexity: O(n)**

- We traverse the string once.
- Each dictionary lookup and update takes O(1) average time.
- Therefore, total time complexity is O(n).

**Space Complexity: O(k)**

- We use a dictionary to store character frequencies.
- Here, k represents the number of distinct characters.
- In the worst case, space complexity is O(n).

### Highest Frequency Character

- Time Complexity: O(n)
- Space Complexity: O(k)

### First Non-Repeating Character

- Time Complexity: O(n)
- Space Complexity: O(k)
*******************************************************************************************************************************************************************************************************************
 6. Four Problems That Use Frequency Counting

### Problem 1: Valid Anagram

Check whether two strings contain the same characters with the same frequencies.

```python
def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    freq = {}

    for ch in s1:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in s2:
        if ch not in freq or freq[ch] == 0:
            return False
        freq[ch] -= 1

    return True


print(is_anagram("listen", "silent"))
```

**Output:**

```text
True
```

### Problem 2: Find Duplicate Characters

Find characters that appear more than once in a string.

```python
s = "programming"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

for ch, count in freq.items():
    if count > 1:
        print(ch, count)
```

**Output:**

```text
r 2
g 2
m 2
```

### Problem 3: First Non-Repeating Character

Find the first character that appears only once.

```python
s = "swiss"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

for ch in s:
    if freq[ch] == 1:
        print("First non-repeating character:", ch)
        break
```

**Output:**

```text
First non-repeating character: w
```

### Problem 4: Find the Most Frequent Character

Find the character that occurs the maximum number of times.

s = "banana"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

highest = max(freq, key=freq.get)

print("Most frequent character:", highest)
print("Frequency:", freq[highest])

**Output:**

Most frequent character: a
Frequency: 3


## Conclusion:
Character frequency counting is an important string problem in Data Structures and Algorithms.
Using dictionaries makes frequency counting simple and efficient.
Understanding this technique helps solve problems such as valid anagrams, duplicate characters, highest frequency characters, and first non-repeating characters.
*******************************************************************************************************************************************************************************************************************
*******************************************************************************************************************************************************************************************************************

