#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 5 - Frequency Distributions
#  Application: Test frequency table generator.
#  Description: This program validates that two data sequence values
#               are in a specified range. One data sequence will be
#               provided by the assignment, and the second will pertain
#               to the "Big Data Project of Interest" below. Then, both
#               sequences will be inputted into print_frequency_table()
#               to display a sorted frequency table of their datasets.
#  Testing Validation: Commented out copy of test run
#                      after program test source
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab5test.py
#  Date: 03/03/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

##### Program test beginning. #####

from NatalieLuongLab5 import print_frequency_table

def main():
    """
    This main function implements two test data sequences:
    one given by the assignment,
    one representing the number of likes in different posts
    sourced from Kaggle.com, Social Media Engagement Dataset.
    Each data sequence has a corresponding valid range, and these
    sequence-range pairs are stored in a list, so that it can
    be iterated over to run both test cases.
    Inputs: None
    Outputs: None
    """
    # Test data sequence one (given by assignment):
    data_sequence_one = [3,1,1,5,3,1,2,2,3,5,3,5,4,4,6,7,6,7,5,7,8,3,8,2,3,4,1,5,6,7]
    range_one = [0,9]

    # Test data sequence two (from big data project of interest)
    data_sequence_two = [85,85,58,29,34,10,90,90,90,18,12,56,15,14,55,44,58,21,86,14,100]
    range_two = [0,100]

    # Store all sequence to range pairs in a list.
    sequence_range = [data_sequence_one,range_one,data_sequence_two,range_two]

    for i in range(0,len(sequence_range),2):

        # Define current sequence and range
        # for readability.
        current_sequence = sequence_range[i]
        current_sequence_range = sequence_range[i+1]

        # Initialize lower_range and upper_range
        # as specified by the key-value pair.
        lower_range = current_sequence_range[0]
        upper_range = current_sequence_range[1]

        # First, assume the sequence is valid.
        is_valid = True

        # Loops to check validity of each number.
        # If any number in the sequence is not in the range,
        # loop is exited since other numbers do not need to
        # be checked.
        for number in current_sequence:
            if number < lower_range or number > upper_range:
                is_valid = False
                break

        # If the sequence is valid, the table will be printed.
        if is_valid:
            print_frequency_table(current_sequence)
        else:
            print(f"The test sequence is not in the valid range {current_sequence_range}: \n{current_sequence}")

# Call to main.
if __name__ == "__main__":
    main()


##### Program test ending. #####



##### Program test run #####
'''
ITEM FREQUENCY
1      4
2      3
3      6
4      3
5      5
6      3
7      4
8      2
ITEM FREQUENCY
10     1
12     1
14     2
15     1
18     1
21     1
29     1
34     1
44     1
55     1
56     1
58     2
85     2
86     1
90     3
100    1
'''