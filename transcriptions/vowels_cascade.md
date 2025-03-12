Rachel Chen
July 13 2023

## Idea
If we change the specifications of code that takes part in the functionality of other pieces of code, we want the LLM to be able to identify the other pieces of code and recheck that the specifications of the other pieces of code holds true with the change.

## Playground Exploration
**System** You are an assistant who completes Python functions given certain specifications: the names and the docstrings. The completed functions must pass a given set of test cases, if given.

**User** Given that you have the knowledge of the function:
```python
def count_vowels(str)
```
that Returns the number of vowels given a string.

Complete the function:
```python
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass
```
Such that
```python
assert average_vowels_count(["Hello", "World", "my", "real", "name", "is", "Rachel"]) == 2
```

**Assistant** Here's the completed function:

```python
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    total_vowels = 0

    for string in arrStr:
        total_vowels += count_vowels(string)

    return total_vowels // len(arrStr) + (total_vowels % len(arrStr) != 0)
```

Explanation:
1. Initialize a variable `total_vowels` to keep track of the total number of vowels in all the strings.
2. Iterate through each string in the input `arrStr`.
3. For each string, call the `count_vowels` function to get the number of vowels and add it to `total_vowels`.
4. After looping through all the strings, calculate the average by dividing `total_vowels` by the number of strings in `arrStr`.
5. Lastly, round up the calculated average by adding `1` if there is a remainder after integer division.

Now you can use `assert average_vowels_count(["Hello", "World", "my", "real", "name", "is", "Rachel"]) == 2`

**User** Complete the function:
```python
def count_vowels(str):
    """ Returns the array of vowels in a string """
    pass
```
Such that `assert count_vowels("Rachel") == ["a", "e"]`

However, make the appropriate changes to the functions which depend on `count_vowels`. Here are the list of functions that depend on `count_vowels`, their implementation, and reconfigure their implementation as needed such that their tests remain true:
1.
```python
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    total_vowels = 0

    for string in arrStr:
        total_vowels += count_vowels(string)

    return total_vowels // len(arrStr) + (total_vowels % len(arrStr) != 0)
```
Such that `assert average_vowels_count(["Hello", "World", "my", "real", "name", "is", "Rachel"]) == 2`

**Assistant** Sure! Here's the updated implementation for the `count_vowels` function and the `average_vowels_count` function:

```python
def count_vowels(string):
    """ Returns the array of vowels in a string """
    vowels = []

    for char in string:
        if char.lower() in 'aeiou':
            vowels.append(char)

    return vowels


def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    total_vowels = 0

    for string in arrStr:
        total_vowels += len(count_vowels(string))

    return total_vowels // len(arrStr) + (total_vowels % len(arrStr) != 0)
```

Explanation:
1. In the `count_vowels` function, initialize an empty list `vowels` to store the vowels found in the string.
2. Iterate over each character in the input `string`.
3. Check if the lowercase version of the character is a vowel. If it is, append it to the `vowels` list.
4. After looping through all the characters in the string, return the `

## My Analysis
GPT responds well and correctly changed average_vowels_count to include the new implementation/specification of count_vowels.

## Futher Talk
- What if there was a more complex example where the specification of count_vowels just becomes not useful for average_vowels_count. Will GPT understand to implement average_vowels_count without count_vowels?
- How complex can this web get?
- How do we begin to implement system using synth

## Implementation of Synth Cascading Effect Brainstorm
- Need something to detect a change in specification for a function that already has an implementation stored in cache -> Easy, you can store a boolean isChanged and it checks whether or not the specification still matches the one found in cache
- One boolean isChanged is turned True, we cna begin the same prompting we had above
- We need to store the opposite connection between synth_depend such that a function knows which functions depend on it. We can call this synth_responsibilities
- We can prompt the responsibilities the same way as above