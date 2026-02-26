
# Test file for OpenClaw review
from os import *  # Bad: wildcard import

def calculate_total(items):
    print("Calculating total...")  # Bad: print statement
    total = 0
    for item in items:
        total += item
    print(f"Total is: {total}")  # Bad: another print
    return total

def process_data(data):
    # Good function
    result = [x * 2 for x in data]
    return result
