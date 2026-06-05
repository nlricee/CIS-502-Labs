#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 7 - Data Munging
#  Application: Apply regular expressions to format conversion
#  Description: This program validates and converts a date in the
#               format "mm/dd/yyyy" to the format "month day, year"
#               according to the Gregorian calendar. Then, the
#               program will prompt the user for five date conversion:
#               the firth three are valid user inputs, the fourth is a
#               leap year, and the fifth is an invalid user input.
#               Lastly, the converted formats (if valid) are displayed.
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab7.py
#  Date: 03/17/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)



##### Program source beginning. #####

import re

# A constant list to hold all month names
INDEX_TO_MONTH = ['January', 'February', 'March', 'April',
                  'May', 'June', 'July', 'August', 'September',
                  'October', 'November', 'December']

# A constant list to hold maximum days in all respective months
# according to the Gregorian calendar
DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# A constant integer representing the minimum days in a month
MIN_DAYS_IN_MONTH = 1

# A constant integer that represents the maximum days
# in February during leap years
FEB_DAYS_LEAP_YEAR = 29

# Constant integers representing the maximum
# years in the specific range
# 01/01/1000 - 12/31/2999
MIN_YEAR = 1000
MAX_YEAR = 2999


def is_valid_day(month, day, year):
    """
    This helper function determines if a day
    is valid for a given month and year.
    First, it checks if the year is a leap year.
    Then, for all months except February, it will
    determine if the day is valid depending on the
    month's respective value in DAYS_IN_MONTH. It
    will also check if the day is greater or equal to
    the MIN_DAYS_IN_MONTH, which will be 1 for all months.
    Next, the process is the same for February if the
    year is not a leap year. If it is a leap year,
    FEB_DAYS_LEAP_YEAR will be used instead of the value
    in DAYS_IN_MONTH.
    Finally, the function will return True or False
    depending on if the day is in the range of values
    specified above.
    Input: month - integer representing the month (1-12)
           day - integer representing the day
           year - integer representing the year
    Output: boolean
            - True if the day is valid for a given month and year
            - False if the day is not valid for a given month and year
    """
    # Assume month is valid (1-12)
    # First, check if the year is a leap year.
    is_leap_year = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    # Then, check if the day is in the valid range
    # between the minimum days (1) and the maximum days

    # If the month is not February, the day will be
    # checked if it is in the valid range
    if month != 2:
        # Index is month-1 because January is represented by 01
        # in the mm format, but the list starts at the zero index
        # Returns True if in range, False if else
        return DAYS_IN_MONTH[month - 1] >= day >= MIN_DAYS_IN_MONTH
    # If the month is February, the day will be checked
    # depending on if the inputted year is a leap year
    else:
        # If it is a leap year, the maximum days will be determined
        # by FEB_DAYS_LEAP_YEAR instead of the corresponding one in
        # DAYS_IN_MONTH
        if is_leap_year:
            return FEB_DAYS_LEAP_YEAR >= day >= MIN_DAYS_IN_MONTH
        # If it is not a leap year, the day will be evaluated
        # normally (the same as the first if-statement).
        else:
            return DAYS_IN_MONTH[month - 1] >= day >= MIN_DAYS_IN_MONTH




def my_date_formatter(date):
    """
    This function converts an inputted date in
    the format of "mm/dd/yyyy" to the format of
    "month day, year" using the is_valid_day()
    helper function.
    First, a regular expression is used to see
    if the date matches the specified format.
    If it is not, a SystemExit exception is raised,
    and a message is printed to the user.
    If it is a match, the date will be split to
    extract the month, day, and year components,
    converting them into integers. Passing these
    integer components into is_valid_day() and
    checking if the year is in the specified range
    of 01/01/1000 - 12/31/2999, the converted date
    will be printed if both conditions are met, and
    a message will be printed if not.
    Inputs: date - string representing the date
    Outputs: None
    """

    # The required input format is mm/dd/yyyy
    valid_format = r"^\d{2}/\d{2}/\d{4}$"

    # Regular expression used to validate
    # user input date format
    if re.match(valid_format, date):
        # Split input string into respective
        # month, day, year components
        date_split = date.split('/')

        # Extracts each component as an integer
        month = int(date_split[0])
        day = int(date_split[1])
        year = int(date_split[2])

        # Since the month names are stored starting
        # at the zeroth index, the actual index will
        # be the month minus one.
        month_name = INDEX_TO_MONTH[month - 1]

        # Validate dd using the Gregorian calendar
        # via the is_gregorian_date() function.

        # If the date is valid, then the converted date will be printed.
        # To be valid, it must pass through is_valid_day() and be in
        # the specific range of 01/01/1000 - 12/31/2999
        if is_valid_day(month, day, year) and (MIN_YEAR <= year <= MAX_YEAR):
            print(f"The converted date is: {month_name} {date_split[1]}, {date_split[2]}")
        # If not, a message will be printed.
        else:
            print("The date is not valid and cannot be converted into the format: month day, year")

    # If the format is incorrect,
    # SystemExit exception is raised,
    # and a message is printed in the console.
    else:
        raise SystemExit("Invalid date format")

def main():
    """
    This main function loops five times to obtain
    five user-inputted values.
    The first three test cases are valid user input.
    Examples:
            '01/01/1000' - Test minimum in specific range
            '12/31/2999' - Test maximum in specific range
            '01/01/2018' - Test assignment example
    The fourth test case is a leap year:
    Examples:
            '02/29/2000'
                Condition 1: 2000 % 4 == 0
                Condition 2: 2000 % 100 == 0
                    a) 2000 % 400 == 0
    The fifth test case is an invalid user input
    Examples:
            'Python is a snake'
                An invalid input is defined as an
                input that is not in the format of
                mm/dd/yyyy, so an exception will be thrown.
    Inputs: None
    Outputs: None
    """
    # Prompt user to obtain five date values
    for i in range (0,5):
        user_date = input("Enter a date (mm/dd/yyyy): ")
        my_date_formatter(user_date)

# Call to main
if __name__ == '__main__':
    main()

##### Program source ending. #####

'''
Enter a date (mm/dd/yyyy): 01/01/1000
The converted date is: January 01, 1000
Enter a date (mm/dd/yyyy): 12/31/2999
The converted date is: December 31, 2999
Enter a date (mm/dd/yyyy): 01/01/2018
The converted date is: January 01, 2018
Enter a date (mm/dd/yyyy): 02/29/2000
The converted date is: February 29, 2000
Enter a date (mm/dd/yyyy): Python is a snake
Invalid date format
'''