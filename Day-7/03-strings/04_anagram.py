# ============================================================
# File: 04_anagram.py
# Topic: Check if two strings are anagrams
# ============================================================

def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    return sorted(s1) == sorted(s2)

print(is_anagram("listen", "silent"))   # True
print(is_anagram("hello", "world"))     # False


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to check if two strings are anagrams.
Use the code in 04_anagram.py.

Also explain:
1. Why do we first check the length?
2. Is sorting the best approach? What is a better approach using dictionary?
3. Time complexity of both approaches
4. Give the full dictionary based solution
5. 3 related interview questions
"""
*********************************************************************************************************************************************************************************************************************
*********************************************************************************************************************************************************************************************************************
Topic: Check Whether Two Strings Are Anagrams in Python

 1. Explain How to Check If Two Strings Are Anagrams
An Anagram is a word or string formed by rearranging the characters of another word or string.
Both strings must contain:
- The same characters.
- The same number of occurrences of each character.
- The same length.

Examples:

- `listen` and `silent` → Anagram
- `hello` and `world` → Not Anagram
- `race` and `care` → Anagram

### Approach (Using Sorting)

We can use the built-in `sorted()` function to check whether two strings are anagrams.

**Python Code:**

```python
def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False
return sorted(s1) == sorted(s2)
print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
```

**Output:**

```text
True
False
```

Explanation:
1. Take two input strings.
2. First, compare their lengths.
3. If their lengths are different, return `False`.
4. Otherwise, sort both strings alphabetically.
5. Compare the sorted strings.
6. If both are equal, return `True`; otherwise, return `False`.
*********************************************************************************************************************************************************************************************************************
2. Why Do We First Check the Length?
We check the length of both strings to avoid unnecessary operations.
Example:

```python
s1 = "hello"
s2 = "worlds"

if len(s1) != len(s2):
    print("Not Anagram")
```

**Output:**

```text
Not Anagram
```

Reasons:
1. Anagrams must contain the same number of characters.
2. Different lengths automatically mean the strings are not anagrams.
3. It avoids unnecessary sorting or dictionary operations.
4. It improves efficiency by rejecting invalid inputs early.

**Key Point:** Checking the length first is a simple optimization.
*********************************************************************************************************************************************************************************************************************
 3. Is Sorting the Best Approach? What Is a Better Approach Using Dictionary?
Sorting is a simple approach, but it is not always the most efficient.
A better approach is to use a **Dictionary for Frequency Counting**.
Instead of sorting the strings, we count how many times each character appears.
  
 Dictionary-Based Approach:
1. Check whether both strings have equal lengths.
2. Create an empty dictionary.
3. Count the frequency of every character in the first string.
4. Decrease the frequency for every character in the second string.
5. If a character is missing or its count becomes insufficient, return `False`.
6. If all counts match, return `True`.

**Example:**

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
print(is_anagram("hello", "world"))
print(is_anagram("race", "care"))
```

**Output:**

```text
True
False
True
```

### Dry Run

Input:

```python
s1 = "listen"
s2 = "silent"
```

**Step 1: Count characters in the first string.**

```text
{
'l': 1,
'i': 1,
's': 1,
't': 1,
'e': 1,
'n': 1
}
```

**Step 2: Check the second string.**

Each character in `silent` is found in the dictionary, and its frequency is decreased by 1.

**Step 3: Final Result**

All character frequencies become zero.

Therefore, both strings are anagrams.
*********************************************************************************************************************************************************************************************************************
 4. Time Complexity of Both Approaches

| Approach | Time Complexity | Space Complexity |
|---|---|---|
| Sorting | O(n log n) | O(n) |
| Dictionary | O(n) average | O(k) |

Here:
- `n` = Length of the string.
- `k` = Number of distinct characters.

### Sorting Approach

- Sorting both strings takes O(n log n).
- Comparing the sorted strings takes O(n).
- Overall time complexity is O(n log n).

### Dictionary Approach

- Counting characters takes O(n) average time.
- Checking the second string takes O(n) average time.
- Overall time complexity is O(n).
- The dictionary requires O(k) extra space.

**Conclusion:** The dictionary approach is generally more efficient for frequency-based anagram checking.
*********************************************************************************************************************************************************************************************************************
5. Three Related Interview Questions

### Problem 1: Valid Anagram

Check whether two strings are anagrams.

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

### Problem 2: Find the First Non-Repeating Character

Find the first character that appears only once.

```python
def first_non_repeating(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating("swiss"))
```

**Output:**

```text
w
```

### Problem 3: Find Duplicate Characters in a String

Find all characters that appear more than once.

```python
def find_duplicates(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch, count in freq.items():
        if count > 1:
            print(ch, count)


find_duplicates("programming")
```

**Output:**

```text
r 2
g 2
m 2
```

Conclusion:
Anagram checking is an important string-based problem in Data Structures and Algorithms.
We can solve this problem using sorting and dictionary-based frequency counting.
The dictionary approach provides O(n) average time complexity and is more efficient than sorting for this problem.
*********************************************************************************************************************************************************************************************************************
*********************************************************************************************************************************************************************************************************************



