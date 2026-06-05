#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 6 - Pandas
#  Application: Use pandas methods to insert and analyze data
#               into a DataFrame.
#  Description: This program performs tasks on temperature readings
#               with pandas DataFrames, such as creating DataFrames
#               with customized indices, accessing its columns and
#               rows using loc and iloc, implementing the describe()
#               method to display descriptive statistics, transposing
#               the DataFrame using the T attribute, and sorting
#               columns alphabetically.
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab6.py
#  Date: 03/10/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

import pandas as pd

##### Program source/test ending. #####
def main():
    """
    This main function implements the listed assignment tasks from
    steps one to ten, and prints the result at each step for test
    demonstration display.
    Inputs: None
    Outputs: None
    """


    print('Test Demonstration for Steps 1-10:')

    # Step 1: Create a DataFrame named temperatures from a
    # dictionary of three temperature readings each for
    # 'Maxine', 'James', and 'Amanda'.

    # First, create a dictionary with the testing values.
    temps = {
        'Maxine': [98.6, 96.9, 97.7],
        'James': [98.9, 100.3, 101.1],
        'Amanda': [98.5, 98.3, 98.7]
    }

    # Then, using the pandas module, create a DataFrame
    # using temps.
    temperatures = pd.DataFrame(temps)

    # Finally, print out the result from this step for testing.
    print('Test for Step 1:')
    print(temperatures)
    print()

    # Step 2: Recreate the DataFrame temperatures in Part (1)
    # with custom indices using the index keyword argument
    # and a list containing 'Morning', 'Afternoon and 'Evening'.

    # First, use the index keyword argument and a list containing
    # Morning, Afternoon, and Evening to recreate temperatures
    # with custom indices.
    temperatures.index = ['Morning','Afternoon','Evening']

    # Finally, print out the result from this step for testing.
    print('Test for Step 2:')
    print(temperatures)
    print()

    # Step 3: Select from temperatures the column of
    # temperature readings for 'Maxine'.

    # First, access the column 'Maxine' to get all
    # temperature readings for that column.
    maxine_temp_readings = temperatures['Maxine']

    # Finally, print out the result from this step for testing.
    print('Test for Step 3:')
    print(maxine_temp_readings)
    print()

    # Step 4: Select from temperatures the row of 'Morning'
    # temperature readings.

    # First, select the row of 'Morning' using the loc attribute.
    morning_temp_readings = temperatures.loc['Morning']

    # Finally, print out the result from this step for testing.
    print('Test for Step 4:')
    print(morning_temp_readings)
    print()

    # Step 5: Select from temperatures the rows for 'Morning'
    # and 'Evening' temperature readings.

    # First, select the rows for Morning and Evening using slicing
    # with the loc attribute.
    morning_evening_temp_readings = temperatures.loc['Morning':'Afternoon']

    # Finally, print out the result from this step for testing.
    print('Test for Step 5:')
    print(morning_evening_temp_readings)
    print()

    # Step 6: Select from temperatures the columns of temperature
    # readings for 'Amanda' and 'Maxine'.

    # First, select a subset of all row temperature readings
    # (using slicing) and the columns of Amanda and Maxine
    # (using list) by index using the iloc attribute.
    amanda_maxine_all_temp_readings = temperatures.iloc[0:3,[0,2]]

    # Finally, print out the result from this step for testing.
    print('Test for Step 6:')
    print(amanda_maxine_all_temp_readings)
    print()

    # Step 7: Select from temperatures the elements for 'Amanda',
    # and 'Maxine', in the 'Morning' and 'Afternoon'.

    # First, select a subset of the rows Morning and Afternoon
    # (using slicing) and the columns of Amanda and Maxine
    # (using list) by index using the iloc attribute.
    amanda_maxine_m_a_temp_readings = temperatures.iloc[0:2, [0, 2]]

    # Finally, print out the result from this step for testing.
    print('Test for Step 7:')
    print(amanda_maxine_m_a_temp_readings)
    print()

    # Step 8: Use the describe method to provide temperatures'
    # descriptive statistics.

    # First, use the set_option() method to set the precision
    # of the temperature readings to 1 decimal place when
    # displayed.

    pd.set_option('display.precision', 1)

    # Then, use the describe() method to obtain a descriptive
    # statistics of temperatures.

    temp_descriptive_statistics = temperatures.describe()

    # Finally, print out the result from this step for testing.
    print('Test for Step 8:')
    print(temp_descriptive_statistics)
    print()

    # Step 9: Transpose temperatures.

    # First, transpose the DataFrame with the T attribute.
    temperatures_transpose = temperatures.T

    # Finally, print out the result from this step for testing.
    print('Test for Step 9:')
    print(temperatures_transpose)
    print()

    # Step 10: Sort temperatures so that its column names
    # are in alphabetical order.

    # First, sort the columns by indices in alphabetical order.
    # axis=1 represents the columns so that the columns
    # will be sorted instead of the rows.
    temperatures_column_sorted = temperatures_transpose.sort_index(axis=1)

    # Finally, print out the result from this step for testing.
    print('Test for Step 10:')
    print(temperatures_column_sorted)
    print()

# Call to main
if __name__ == '__main__':
    main()

##### Program source/test ending. #####

'''
Test Demonstration for Steps 1-10:
Test for Step 1:
   Maxine  James  Amanda
0    98.6   98.9    98.5
1    96.9  100.3    98.3
2    97.7  101.1    98.7

Test for Step 2:
           Maxine  James  Amanda
Morning      98.6   98.9    98.5
Afternoon    96.9  100.3    98.3
Evening      97.7  101.1    98.7

Test for Step 3:
Morning      98.6
Afternoon    96.9
Evening      97.7
Name: Maxine, dtype: float64

Test for Step 4:
Maxine    98.6
James     98.9
Amanda    98.5
Name: Morning, dtype: float64

Test for Step 5:
           Maxine  James  Amanda
Morning      98.6   98.9    98.5
Afternoon    96.9  100.3    98.3

Test for Step 6:
           Maxine  Amanda
Morning      98.6    98.5
Afternoon    96.9    98.3
Evening      97.7    98.7

Test for Step 7:
           Maxine  Amanda
Morning      98.6    98.5
Afternoon    96.9    98.3

Test for Step 8:
       Maxine  James  Amanda
count     3.0    3.0     3.0
mean     97.7  100.1    98.5
std       0.9    1.1     0.2
min      96.9   98.9    98.3
25%      97.3   99.6    98.4
50%      97.7  100.3    98.5
75%      98.2  100.7    98.6
max      98.6  101.1    98.7

Test for Step 9:
        Morning  Afternoon  Evening
Maxine     98.6       96.9     97.7
James      98.9      100.3    101.1
Amanda     98.5       98.3     98.7

Test for Step 10:
        Afternoon  Evening  Morning
Maxine       96.9     97.7     98.6
James       100.3    101.1     98.9
Amanda       98.3     98.7     98.5
'''