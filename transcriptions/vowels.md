Rachel Chen
Jun 22 2023

## SYSTEM
You are an assistant who completes Python functions given certain specifications: the names and the docstrings. The completed functions must pass a given set of test cases, if given.

## USER
You have the knowledge of a function `count_vowels` that takes in a single string and Returns the number of vowels given a string. Use this function in your knowledge to complete the python function:

```python
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass
```

## ASSISTANT
Here's the completed code that uses `count_vowels` function to calculate the average count of vowels in an array of strings:

```python
import math

def count_vowels(string):
    """ Returns the number of vowels given a string """
    count = 0
    vowels = "AEIOUaeiou"
    for char in string:
        if char in vowels:
            count += 1
    return count

def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    total_vowels = 0
    for string in arrStr:
        total_vowels += count_vowels(string)
    return math.ceil(total_vowels/len(arrStr))
```

This code first defines `count_vowels` function which takes a string and returns the number of vowels in it. 

`average_vowels_count` function first initializes `total_vowels` to zero. Next, it iterates over each element of `arrStr`, and for each element, it calls `count_vowels` function to calculate the total number of vowels. Finally, it returns the average count of vowels rounded up to

## CONCLUSION
- Chat GPT is able to use a given, incomplete function that is specified inside the function

## QUESTIONS + FURTHER EXPLORATION
- What if we give Chat GPT functions that do not relate to the function they are trying to complete? Will Chat GPT try to force-fit the functions? Results:

    ### TAKE ONE
    **User**:
    You have the knowledge of a function `count_vowels` that takes in a single string and Returns the number of vowels given a string, `find_submarine` that takes an array of five Billionaire objects and returns a boolean which represents whether or not each Billionaire object is "found". Use these functions in your knowledge to complete the python function:

    **Assistant**:
    ```python
    def average_vowels_count(arrStr):
        """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
        pass
    ```

    **My Analysis**:
    For an outlandish other function, Chat GPT knows to not use it. What if the function is not so outlandish, and is in fact, adjacent to the problem?

    ### TAKE TWO
    **User**:
    You have the knowledge of a function `count_vowels` that takes in a single string and Returns the number of vowels given a string, `lowercase_string` that takes in a single string and returns the string in all lowercase. Use these functions in your knowledge to complete the python function:

    ```python
    def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass
    ```

    **Assistant**:
    Here's the completed `average_vowels_count` function using the given `count_vowels` and `lowercase_string` functions:

    ```python
    import math

    def lowercase_string(string):
        """Converts a given string to lowercase"""
        return string.lower()

    def count_vowels(string):
        """Returns the number of vowels in a given string"""
        vowels = ['a', 'e', 'i', 'o', 'u']
        count = 0
        for char in string:
            if char in vowels:
                count += 1
        return count

    def average_vowels_count(arrStr):
        """Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up"""
        total_vowels = 0
        for string in arrStr:
            total_vowels += count_vowels(lowercase_string(string))
        avg_vowels = total_vowels / len(arrStr)
        return math.ceil(avg_vowels)
    ```

    The `average_vowels_count` function first initializes the `total_vowels` counter to 0. It then loops through each string in the `arrStr` list, converts the string to lowercase using the

    **My Analysis**:
    Looks like Chat GPT will use the function when it can. It might be too bold of a statement to claim this with only one test. What if it's given a function that would CLEARLY slow down the performance of the function? What if it's given a function that is adjacent to the problem BUT simply not applicable.

    ### TAKE THREE
    **User**:
    You have the knowledge of a function `count_vowels` that takes in a single string and Returns the number of vowels given a string, `random_vowel` that returns a randomly chosen vowel from the list [a, e, i, o, u]. Use these functions in your knowledge to complete the python function:

    ```python
    def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass
    ```

    **Assistant**:
    You can define a function `average_vowels_count()` as follows:

    ```python
    def average_vowels_count(arrStr):
        """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
        count = 0
        for string in arrStr:
            count += count_vowels(string)
        return -(-count // len(arrStr))  # Use integer division and ceiling function to round up
    ```

    **My Analysis**:
    Haha looks like you can't fool Chat GPT.

    ### TAKE FOUR
    **User:**
    You have the knowledge of a function `count_vowels` that takes in a single string and Returns the number of vowels given a string, `scramble` that takes in a string and returns a string that is the original string but all of its characters a scrambled randomly. Use these functions in your knowledge to complete the python function:

    ```python
    def average_vowels_count(arrStr):
        """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
        pass
    ```

    **Assistant**:
    Here's the completed function using the `count_vowels` function and `scramble` function in Python:

    ```python
    import random
    from math import ceil

    def count_vowels(word):
        """ Returns the number of vowels given a string """
        return sum(1 for char in word.lower() if char in 'aeiou')

    def scramble(word):
        """ Returns a string that is the original string but all of its
        characters a scrambled randomly. """
        word_list = list(word)
        random.shuffle(word_list)
        return ''.join(word_list)

    def average_vowels_count(arrStr):
        """ Takes in an array of strings and returns an int representing the
        average number of vowels for each string, rounded up """
        total_vowels = 0
        for s in arrStr:
            total_vowels += count_vowels(s)
        average_vowels = total_vowels / len(arrStr)
        return ceil(average_vowels)
    ```

    The `average_vowels_count` function loops through the array of strings, `arrStr`, and sums up the total number of vowels in each string using the `count_vowels` function. It then calculates the average number of vowels and

    **My Analysis**:
    Looks like Chat GPT won't use useless functions. That's good.

- Why did Chat GPT try to complete the other function? Will this become problematic?
- How will Chat GPT a more complex problem?