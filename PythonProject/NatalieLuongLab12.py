#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 12 - Multithreaded Programming
#  Application: Using threads in Python
#  Description: Use Python's threading module to work with threads,
#               spawning multiple threads in a program
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File: NatalieLuongLab12.py
#  Date: 05/05/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

import threading

def square_number(numbers):
    """
    This function is the first thread, which has a target function
    of squaring each number in a list of numbers. Then the result
    value is displayed
    Inputs: numbers - list of numbers
    Outputs: None
    """
    print("Thread 1 job one: Square of 3 numbers")

    # For each number in the list,
    # the square of it is computed and displayed.
    for number in numbers:
        result = number ** 2
        print(f"Square of {number} = {result}")
    print()

def cube_number(numbers):
    """
    This function is the second thread, which has a target function
    of cubing each number in a list of numbers. Then the result
    value is displayed.
    Inputs: numbers - list of numbers
    Outputs: None
    """
    print("Thread 2 job two: Cube of 3 numbers")

    # For each number in the list,
    # the cube of it is computed and displayed.
    for number in numbers:
        result = number ** 3
        print(f"Cube of {number} = {result}")
    print()

def main():
    """
    This main function starts the two threads, ensuring that
    the first thread displays its result before the second.
    """

    # Initializes list of numbers and creates two threads
    numbers = [2,4,6]
    thread1 = threading.Thread(target=square_number, args=(numbers,))
    thread2 = threading.Thread(target=cube_number, args=(numbers,))

    # Starts threads
    # Join will wait for the two threads to complete execution
    # which validates that the threads were created successfully
    thread1.start()
    thread1.join()

    thread2.start()
    thread2.join()

if __name__ == "__main__":
    main()

'''
Thread 1 job one: Square of 3 numbers
Square of 2 = 4
Square of 4 = 16
Square of 6 = 36

Thread 2 job two: Cube of 3 numbers
Cube of 2 = 8
Cube of 4 = 64
Cube of 6 = 216
'''