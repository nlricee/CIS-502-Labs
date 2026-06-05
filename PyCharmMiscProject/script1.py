'''

It makes sense that the quality of a data analysis summary is contingent on the quality of the original
data set.
This week’s program will perform a data verification of data files throwing an exception if the data input
file violates certain conditions. If the data file is valid the program will process the data set.

Write a program that enforces the following expectations of a data set file:
The file must exist
The data in the file must have the following format:
1. The file must start with an integer, n
2. The file must contain n data values
The program prompts the user for the name of a file. The file is expected to contain data values. The
first line of the file should contain the total number of values, and the remaining lines contain the data.
Three key potential errors to program for include:
The file might not begin with an integer
There might not be a sufficient number of data values
There may be additional input after reading all data values
For a valid data file, the processing data task is to compute the sum of all the data values in the file.
Print out a result message and resultant sum for a valid data file.
'''

# example file
file = 'test_file.txt'

# Open file and read
with open(file, 'r') as f:

    # The first integer represents the total number of values

    # First, we initialize num so that its in our local namespace
    num = 0
    # Then, we read the first line
    first_line = f.readline()
    # Validate that the file must start with an integer n
    try:
        # Trying to convert the first line to an integer data type
        num = int(first_line)
    # If that doesn't work, then an exception will thrown
    except ValueError:
        # Raise = throw exception
        print("The file does not start with an integer, n")


    # Initialize sum
    sum = 0
    # Loop for n number of times
    for i in range(1,num+1):
        try:
            sum += int(f.readline())
        # Case 1:
        # If we have less than n data values,
        # an IndexError will be thrown.
        except IndexError:
            print("There are less than n data values.")
        # Case 2:
        # If we have a data value that is not an integer,
        # a ValueError will be thrown.
        except ValueError:
            print("The data is not a valid integer.")

    # Case 3: There may be additional input after reading all data values
    # First, try to
    try:
        after_last = f.readline()
    except IndexError:
        print("There are more than n data values.")
















def main():
    # To-do
    num = 5


if __name__ == '__main__':
    main()

