#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 4 - "what if" Statistical Simulation
#  Application: Test statistical simulation.
#  Description: This program validates user input to be
#               in the range of [0-20] and implements
#               NatalieLuongLab4.py to display a
#               statistical simulation of the lab scores.
#  Testing Validation: Commented out copy of test run demonstrations
#                      after program test source.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab4test.py
#  Date: 02/16/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement
#                                 Prediction (Video Algorithm and Product Preferences)


##### Program test beginning. #####

from decimal import Decimal
from NatalieLuongLab4 import display_statistical_simulation

# Constants
PROMPT_MESSAGE = 'Enter score or enter "done" to exit: '
PROMPT_BONUS_MESSAGE = 'Enter bonus score: '
LOWER_VALID_RANGE = 0
UPPER_VALID_RANGE = 20


def main():
    """
    Main method that takes in an indeterminate number
    of lab scores from user input and checks for
    validity (in the range of [0,20])
    before converting into a Decimal object.
    Inputs: None
    Outputs: Display statistical simulation result
    """
    # Initialize empty list for lab score inputs.
    lab_score_list = []

    # First, prompt user for a score.
    value = input('Enter a score: ')

    # Loops for a lab score until user is done.
    while not (value.lower() == 'done'):
        # First, try to convert input into a float type
        # to check if it is valid to be converted
        # into a Decimal object.
        try:
            score = float(value)
            # Reprompts user if score is not in [0,20]
            if score < LOWER_VALID_RANGE or score > UPPER_VALID_RANGE:
                value = input(PROMPT_MESSAGE)
            else:
                # Creates Decimal object for valid inputs
                # to ensure precise calculations.
                decimal_score = Decimal(value)
                # Appends Decimal object to lab_scores_list.
                lab_score_list.append(decimal_score)
                # Reprompts user for another input.
                value = input(PROMPT_MESSAGE)
        # If the input cannot be converted into a float,
        # a ValueError will be thrown and caught.
        except ValueError:
            # Reprompts user for a valid score.
            value = input(PROMPT_MESSAGE)

    # Second, prompt user for a bonus score.
    # Assume input bonus value is not a float.
    # Initialize decimal_bonus value to be Decimal(0).
    is_bonus_value_valid = False
    decimal_bonus = Decimal(0)

    # Loop until valid bonus_value is entered.
    while not is_bonus_value_valid:
        # First, prompt user for a bonus_score,
        # and try to convert input into a float type
        # to check if it is valid to be converted into
        # a Decimal object.
        bonus_value = input(PROMPT_BONUS_MESSAGE)
        try:
            bonus = float(bonus_value)
            # Reprompts user if bonus is not in range [0,20]
            if bonus < LOWER_VALID_RANGE or bonus > UPPER_VALID_RANGE:
                bonus_value = input(PROMPT_BONUS_MESSAGE)
            # Otherwise, convert input to Decimal type
            # and set is_bonus_value_valid to be True
            # to exit the loop.
            else:
                decimal_bonus = Decimal(bonus_value)
                is_bonus_value_valid = True
        # If the input cannot be converted into a float,
        # a ValueError will be thrown and caught.
        except ValueError:
            # Reprompts user for valid bonus_value input.
            bonus_value = input(PROMPT_BONUS_MESSAGE)

    display_statistical_simulation(lab_score_list, decimal_bonus)


    return

# Call to main.
if __name__ == '__main__':
    main()

##### Program test ending. #####


##### Program test run #####
'''
Enter a score: 1
Enter score or enter "done" to exit: 2
Enter score or enter "done" to exit: 3
Enter score or enter "done" to exit: 4
Enter score or enter "done" to exit: 5
Enter score or enter "done" to exit: done
Enter bonus score: 8
Score(s) entered: [1.00, 2.00, 3.00, 4.00, 5.00]
Bonus score entered: 8.00
Average: 3.00
Variance: 2.50
Standard Deviation: 1.58
Minimum: 1.00
You can receive a bump up of 1.40 by replacing the minimum score 1.00 with the bonus score 8.00
'''