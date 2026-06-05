#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 3 - Generating Mathematical Sequences
#  Application: Generating display of a Hailstone sequence
#               and its minimum and maximum.
#  Description: This program validates user inputs of a starting
#               and length value (positive integers), and generates
#               a hailstone sequence of 'length' steps beginning
#               with a given 'start' value, following these rules
#               for each step:
#                   1. If the current number is even, divide it by two.
#                   2. If it is odd, multiply it by three and add one.
#               The sequence stored in a list and its minimum and
#               maximum values are displayed.
#  Testing Validation: Commented out copy of test run
#                      demonstrations in NatalieLuongLab3test.py
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab3.py
#  Date: 02/10/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement
#                                 Prediction (Video Algorithm and Product Preferences)



##### Program source beginning. #####
from functools import reduce


'''
For readability and organization, this function is created
to generate a visual display of the hailstone sequence and 
its maximum and minimum values. 
'''
def print_hailstone(arr,min_value,max_value):
    print('Hailstone Sequence:', arr)
    print('Minimum: ', min_value)
    print('Maximum: ', max_value)


'''
A hailstone sequence is a sequence of integers that begins at
a positive integer start value, following the rule: 
    1. If the current number is even, divide it by two.
    2. If it is odd, multiply it by three and add one.
This function follows this mathematical pattern and its rule until 
it reaches a length value. It also utilizes the built-in reduce 
function from the functools module to find the maximum and 
minimum values in a list. 
'''
def hailstone(start,length):
    # The sequence will begin with the start value.
    arr = [start]
    # Iterates for a length number of times.
    for i in range(0, length-1):
        # Rule 1:
        # If the current number is even,
        # divide it by two.
        if arr[i] % 2 == 0:
            # Add resultant to sequence.
            arr.append(arr[i] // 2)
        # Rule 2:
        # If the current number is odd,
        # multiply it by three and add one.
        else:
            # Add resultant to sequence.
            arr.append(3 * arr[i] + 1)

    # Use a reduction to determine the max
    # and min values of the sequence.
    min_value = reduce(lambda x, y: x if x < y else y, arr)
    max_value = reduce(lambda x, y: x if x > y else y, arr)

    # Display results with a sub-function.
    print_hailstone(arr,min_value,max_value)

# Main function that prompts and validates user inputs
def main():
    # First, assume inputs are not positive integers to start loop.
    is_pos_int = False
    # Initialize start and length values.
    start_int = 0
    length_int = 0
    # Loop until inputs are positive integers.
    while not is_pos_int:
        # First, prompt user inputs, and
        # try to convert inputs into an integer.
        try:
            start = input('Enter a starting value (positive non-zero integer): ')
            length = input('Enter a length (positive non-zero integer): ')
            start_int = int(start)
            length_int = int(length)
            # If both the start and length values are positive integers,
            # our condition will be met, and the inputs are valid.
            if start_int > 0 and length_int > 0:
                is_pos_int = True
        # If the input cannot be converted into an integer,
        # a ValueError will be thrown, and user will be reprompted.
        except ValueError:
            start_int = input('Enter a starting value (positive non-zero integer): ')
            length_int = input('Enter a length (positive non-zero integer): ')
    # Once the inputs are validated,
    # they can be passed through the hailstone() function.
    hailstone(start_int,length_int)

# Call to main.
if __name__ == '__main__':
    main()


##### Program source ending. #####


