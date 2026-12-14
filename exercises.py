# Exercise 1: Remove duplicates while keeping order
# Write a function that takes a list [1, 2, 1, 3, 4, 2] and returns [1, 2, 3, 4]. (Hint: You cannot just use set(), because sets don't keep order).

data = [1,2,1,3,4,2]
def remove_duplicates(list):
    output_list =[]
    for number in list:
        if number not in output_list:
            output_list.append(number)
    return output_list

print(remove_duplicates(data))

# Exercise 2: Group records by department
# Given a list of dicts:
# [{'name': 'Alice', 'dept': 'HR'}, {'name': 'Bob', 'dept': 'Eng'}, {'name': 'Charlie', 'dept': 'HR'}]
# Return a dictionary grouped by department:
# {'HR': [{'name': 'Alice', 'dept': 'HR'}, {'name': 'Charlie', 'dept': 'HR'}], 'Eng': [{'name': 'Bob', 'dept': 'Eng'}]}

dict_list = [
    {'name': 'Alice', 'dept': 'HR'}, 
    {'name': 'Bob', 'dept': 'Eng'}, 
    {'name': 'Charlie', 'dept': 'HR'}]
def group_by_department(list_of_dicts):
    group_dict ={}
    for dict1 in list_of_dicts:
        dept = dict1["dept"]
        if dept not in group_dict:
            group_dict[dept] =[]
        group_dict[dept].append(dict1)
    return group_dict
        
print(group_by_department(dict_list))

# Exercise 3: Count word frequency
# Given a string "the quick brown fox jumps over the lazy dog the fox", return a dictionary of word counts: {'the': 3, 'quick': 1, ...}.
sentence = "the quick brown fox jumps over the lazy dog the fox"
def count_of_words(line):
    count_words={}
    
    
    for word in line.split():
        if word  not in count_words:
            count_words[word] = 1
        else:
            count_words[word]+=1
    return(count_words)

print(count_of_words(sentence))

# Exercise 4: Flatten a nested list
# Given [1, [2, 3], [4, [5, 6]]], return [1, 2, 3, 4, 5, 6].
# (Hint: This is a great place to use recursion or a generator).
list_in_list = [1, [2, 3], [4, [5, 6]]]


def nested_list(list_in_lists):
    single_list = []
    for item in list_in_lists:
        if isinstance(item, list):
            single_list.extend(nested_list(item))
        else:
            single_list.append(item)
    return single_list
print(nested_list(list_in_list))  

# Exercise 5: Stream a large file line by line with a generator
# Write a function read_large_file(file_path) that yields one line at a time instead of reading the whole file into memory. Create a dummy text file and test it.   
from pathlib import Path                     
file_path = Path(r'C:\Users\AIFA USER 126\Downloads\AI Engineer to AI Architect\employee-validator\dummy.txt')


def read_large_file(file_path):
    with open(file_path, newline = "", mode = "r", encoding = "utf-8") as f:
        for sentence in f:
            yield sentence
     
print(read_large_file(file_path))

for line in read_large_file(file_path):
    print(line.strip())  # .strip() removes the trailing newline character

# Exercise 6: Define a custom exception hierarchy
# Create a base exception AppError. Then create ValidationError and DatabaseError that inherit from it. Write a try/except block that catches AppError and prints which specific error occurred.
class AppError(Exception):
    "Base class for application errors"
    pass
class ValidationError(AppError):
    "Raised when there is a validation error"
    pass
class DatabaseError(AppError):
    "Raised when there is a database error"
    pass

def test_exceptions():
    try:
        raise ValidationError("This is a validation error")
    except AppError as e:
        print(f"Caught an application error: {e}")
    try:
        raise DatabaseError("This is a database error")
    except AppError as e:
        print(f"Caught an application error: {e}")

test_exceptions()


# Exercise 7: Reproduce the mutable-default-argument bug on purpose
# Write a function def add_item(item, cart=[]): that appends item to cart and returns it. Call it twice: add_item('apple'), then add_item('banana'). Show the bug. Then fix the function and write a mistake note explaining why the bug happens.

def add_item(item, cart=[]):
    cart.append(item)
    return cart
print(add_item('apple'))
print(add_item('banana'))

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print(add_item_fixed('apple'))
print(add_item_fixed('banana'))

# Exercise 8: Copy vs Deepcopy
# Create a nested list x = [[1, 2], [3, 4]]. Make y = x.copy() (shallow copy). Modify y[0][0] = 99. Print x. What happened? Now do it with import copy; y = copy.deepcopy(x). Write a mistake note explaining the difference.
x = [[1, 2], [3, 4]]
y = x.copy()
y[0][0] = 99
print(x)

import copy
x = [[1, 2], [3, 4]]
y = copy.deepcopy(x)
y[0][0] = 99    
print(x)


# Exercise 9: itertools basics
# Import itertools. Use itertools.chain to combine two lists into one iterable. Then use itertools.groupby to group a list of tuples [('a', 1), ('a', 2), ('b', 3)] by the first element.

import itertools

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = itertools.chain(list1, list2)

tuples = [('a', 1), ('a', 2), ('b', 3)]
grouped = itertools.groupby(tuples, key=lambda x: x[0])

for key, group in grouped:
    print(key, list(group))
    
# Exercise 10: Context Managers
# Write a custom context manager class (using __enter__ and __exit__) or using @contextlib.contextmanager that prints "Starting" when the with block begins and "Finished" when it ends.


class CustomContextManager:
    def __enter__(self):
        print("Starting")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Finished")