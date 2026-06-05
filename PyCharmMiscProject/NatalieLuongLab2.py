##
#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 2 - Generating Measures of Central Tendency
#  Application: Generating display of user's revenue values.
#  Description: This program validates user input to be revenue values, calculates the mean, median,
#               mode (if modal data), and standard deviation, and visually displays them.
#  Testing Validation: Commented out copy of test run demonstrations after program source.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab2.py
#  Date: 02/02/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement Prediction (Video Algorithm and Product Preferences)



##### Program source beginning. #####
import statistics
from decimal import Decimal

# Initialize empty list to store revenue values
revenues_set = []

# Based on the output example, I will define a list to be modal data
# if at least one element in the list appears more than once.
# This function definition checks to see if the list is a modal dataset.
def check_if_modal_data():
    # First, assume that every data is unique.
    is_modal_data = False
    # Then, for each data, the loop will compare it with every data including itself.
    for i in range(len(revenues_set)):
        # This counts how frequent the data appears.
        count = 0
        for j in range(len(revenues_set)):
            # If it appears, the count will increment.
            if revenues_set[i] == revenues_set[j]:
                count += 1
        # Every data will have at least a frequency of one
        # because it will be compared with itself.
        # If at least one data point has a frequency of more than one,
        # (in other words, it appears in the list more than once)
        # then the list is a modal data,
        # and continuing the search will not be necessary,
        # thus it breaks out of the loop.
        if count > 1:
            is_modal_data = True
            break
    # Returns a boolean if the list is a modal data (True) or not (False).
    return is_modal_data


# Main method that takes in and checks user input
def main():
    # First, prompt user for a revenue value.
    value = input('Enter a revenue value (>= 0): ')

    # Loops until user is done.
    while not (value.lower() == 'done'):
        # First, try to convert input into a float type
        # to check if it is valid for monetary amounts.
        try:
            num = float(value)
            # Reprompts user if revenue value is negative.
            if num < 0:
                value = input('Enter value (>= 0) or enter "done" to exit: ')
            else:
                # Creates Decimal object for valid inputs to ensure precise monetary calculations.
                decimal_revenue = Decimal(value)
                # Appends Decimal object to the revenues_set list.
                revenues_set.append(decimal_revenue)
                # Reprompts user for another input.
                value = input('Enter a revenue value (>= 0) or enter "done" to exit: ')
        # If the input cannot be converted into a float,
        # a ValueError will be thrown and caught.
        except ValueError:
            # Reprompts user for a valid monetary input amount.
            value = input('Enter value (>= 0) or enter "done" to exit: ')


    # Displays statistical information for user (using statistics module):
    # List of revenues, mean, median, mode (if modal data), and standard deviation.

    # Formats the list into a string similar to the assignment example.
    # (If not, the output will either include the quotation marks for each element or
    # it would look similar to [Decimal('0.1'), Decimal('0.2')]).
    print("Revenues: [" + ", ".join(f"{x:.2f}" for x in revenues_set) + "]")

    # First, check if the list is empty.
    # If it is, each statistical information will be outputted as N/A.
    # This will avoid a thrown error in the console (from the statistics module).
    if len(revenues_set) == 0:
        print("Mean: N/A")
        print("Median: N/A")
        print("Standard Deviation: N/A")
    # If the list is not empty, statistical information is available.
    else:
        print("Mean: " + f"{(statistics.mean(revenues_set)):.2f}")
        print("Median: " + f"{(statistics.median(revenues_set)):.2f}")
        # Only prints mode if the set is a modal data.
        # Since the if-statement checks for an empty list (case for non-modal data),
        # only the function check_if_modal_data() will be needed for a final evaluation.
        if check_if_modal_data():
            print("Mode: " + f"{(statistics.mode(revenues_set)):.2f}")
        print("Standard Deviation: " + f"{(statistics.stdev(revenues_set)):.2f}")

    return

# Call to main.
if __name__ == '__main__':
    main()

##### Program source ending. #####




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
'''
Test Run 2
Enter a revenue value (>= 0): -1000
Enter value (>= 0) or enter "done" to exit: 2k
Enter value (>= 0) or enter "done" to exit: hi
Enter value (>= 0) or enter "done" to exit: e12e
Enter value (>= 0) or enter "done" to exit: 225
Enter a revenue value (>= 0) or enter "done" to exit: 365
Enter a revenue value (>= 0) or enter "done" to exit: 122
Enter a revenue value (>= 0) or enter "done" to exit: 77
Enter a revenue value (>= 0) or enter "done" to exit: 56
Enter a revenue value (>= 0) or enter "done" to exit: 71
Enter a revenue value (>= 0) or enter "done" to exit: 77
Enter a revenue value (>= 0) or enter "done" to exit: 168
Enter a revenue value (>= 0) or enter "done" to exit: done
[225.00, 365.00, 122.00, 77.00, 56.00, 71.00, 77.00, 168.00]
Mean: 145.12
Median: 99.50
Mode: 77.00
Standard Deviation: 105.90
'''




'''
Test Run 1 Data

company,state,revenue
Haddad's,CA,239.5
Westfield,NJ,53.9
The Store,AZ,211.5
Hipster's,MY,11.98
Dothraki Fashions,MN,5.98
Awful's,VA,23.95
The Clothiers,TX,115.2
'''
'''
Test Run 2 Data
Revenue Values Application to Big Data Topic (Social Media User Engagement)
Source: https://www.kaggle.com/datasets/lastman0800/social-media-dataset

company,industry,sales_revenue_billions
Samsung Electronics,Electronics,225
Apple Inc.,Technology,365
Huawei Technologies,Telecommunications,122
Sony Corporation,Electronics,77
LG Electronics,Electronics,56
Panasonic Corporation,Electronics,71
Intel Corporation,Technology,77
Microsoft Corporation,Technology,168
'''

