##
#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 2 - Generating Measures of Central Tendency
#  Application: Generating display of user's revenue values.
#  Description: This program validates user revenue values, calculates the mean, median,
#               mode (if modal data), and standard deviation, and visually displays them.
#  Testing Validation: Commented out copy of test run demonstrations after program source.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab2.py
#  Date: 02/02/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement Prediction (Video Algorithm and Product Preferences)
import statistics
from decimal import Decimal

# Initialize list to store revenue values
revenues_set = []

# This function definition checks to see if the list is a modal dataset.
def check_if_modal_data():
    # First, assume that every data is unique.
    is_modal_data = False
    # Then, for each data, the loop will compare it with every data.
    for i in range(len(revenues_set)):
        # This counts how frequent the data appears.
        count = 0;
        for j in range(len(revenues_set)):
            # If it appears, the count will increment.
            if revenues_set[i] == revenues_set[j]:
                count += 1
        # Every data will have at least a frequency of one
        # because it will be compared with itself.
        # If at least one data point has more than a frequency of one,
        # (in other words, it appears in the list more than once)
        # then that means the list is a modal data,
        # and continuing the search will not be necessary.
        if count > 1:
            is_modal_data = True
            break
    # Returns a boolean if the list is a modal data or not.
    return is_modal_data


# Main method
def main():
    # Prompt user for revenue values
    value = input('Enter a revenue value (>= 0): ')

    # Loops until user is done
    while not (value.lower() == 'done'):
        # First, try to convert input into a float type
        try:
            num = float(value)
            # Reprompts user if revenue value is negative.
            if (num < 0):
                value = input('Enter value (>= 0) or enter "done" to exit: ')
            else:
                # Creates Decimal object for valid inputs to ensure precise monetary calculations.
                decimal_revenue = Decimal(value)
                # Appends Decimal object to the revenues_set list.
                revenues_set.append(decimal_revenue)
                # Continues to prompt user until done.
                value = input('Enter a revenue value (>= 0) or enter "done" to exit: ')
        # If the input cannot be converted into a float,
        # an error will be thrown and caught.
        except ValueError:
            #Reprompts user for a valid monetary input amount
            value = input('Enter value (>= 0) or enter "done" to exit: ')

    # Displays statistical information for user:
    # List of revenues, mean, median, mode, standard deviation.
    print("[" + ", ".join(f"{x:.2f}" for x in revenues_set) + "]")
    print("Mean: " + f"{(statistics.mean(revenues_set)):.2f}")
    print("Median: " + f"{(statistics.median(revenues_set)):.2f}")
    # Only prints mode if the set is a modal data.
    if check_if_modal_data():
        print("Mode: " + f"{(statistics.mode(revenues_set)):.2f}")
    print("Standard Deviation: " + f"{(statistics.stdev(revenues_set)):.2f}")

    return

if __name__ == '__main__':
    main()

'''
Test Run 1
Enter a revenue value (>= 0): -1
Enter value (>= 0) or enter "done" to exit: 1d
Enter value (>= 0) or enter "done" to exit: hello
Enter value (>= 0) or enter "done" to exit: e12
Enter value (>= 0) or enter "done" to exit: 239.5
Enter a revenue value (>= 0) or enter "done" to exit: 53.9
Enter a revenue value (>= 0) or enter "done" to exit: 211.5
Enter a revenue value (>= 0) or enter "done" to exit: 11.98
Enter a revenue value (>= 0) or enter "done" to exit: 5.98
Enter a revenue value (>= 0) or enter "done" to exit: 23.95
Enter a revenue value (>= 0) or enter "done" to exit: 115.2
Enter a revenue value (>= 0) or enter "done" to exit: done
[239.50, 53.90, 211.50, 11.98, 5.98, 23.95, 115.20]
Mean: 94.57
Median: 53.90
Standard Deviation: 96.97
'''

