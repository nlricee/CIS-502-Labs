#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 10 - Metaclass Usage Application
#  Application: Interpolating camelCase into snake_case
#  Description: Implements User methods to test the
#               interpolation of camelCase into snake_case
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  nlcase_user.py
#  Date: 04/21/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)
from nlcase_user import User

def main():
    """
    This main function invokes the methods from User
    and utilizes doctests to check if the interpolation
    of camelCase to snake_case works.


    >>> user = User("Natalie", "Luong")
    >>> user.getDisplayName()
    'Natalie Luong'
    >>> user.get_display_name()
    'Natalie Luong'
    >>> user.greetUser()
    'Hello Natalie Luong!'
    >>> user.greet_user()
    'Hello Natalie Luong!'
    """

if __name__ == '__main__':
    main()


'''
Trying:
    user = User("Natalie", "Luong")
Expecting nothing
ok
Trying:
    user.getDisplayName()
Expecting:
    'Natalie Luong'
ok
Trying:
    user.get_display_name()
Expecting:
    'Natalie Luong'
ok
Trying:
    user.greetUser()
Expecting:
    'Hello Natalie Luong!'
ok
Trying:
    user.greet_user()
Expecting:
    'Hello Natalie Luong!'
ok
1 items had no tests:
    nllab10
1 items passed all tests:
   5 tests in nllab10.main
5 tests in 2 items.
5 passed and 0 failed.
Test passed.
'''