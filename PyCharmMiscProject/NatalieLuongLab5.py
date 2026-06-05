#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 5 - Frequency Distributions
#  Application: Generating frequency table of the
#               frequency distribution of a dataset.
#  Description: This program uses a dictionary to compute and display
#               a frequency table using two functions and their helper
#               functions:
#               my_quicksort() with partition(),
#               print_frequency_table() with find_frequency().
#               Inputted data sequences will be sorted with my_quicksort()
#               and partition() that utilizes the quicksort algorithm for
#               efficiency, and its frequency table will be printed by
#               print_frequency_table() using find_frequency() to count
#               the frequency of each element.
#  Testing Validation: Commented out copy of test run
#                      demonstrations in NatalieLuongLab5test.py
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab5.py
#  Date: 03/03/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

##### Program source beginning. #####

def partition(number_list, low_index, high_index):
    """
    This user-defined helper function helps partition a list
    before my_quicksort sorts the list. A midpoint pivot is
    chosen to create two partitions with low and high values.
    Inputs: number_list - list of numbers
            low_index - lower index of number_list
            high_index - higher index of number_list
    Outputs: high_index - updated value of high_index to represent
                          the new "midpoint" of each partition
    """

    # First, initialize the pivot to be the midpoint.
    midpoint = low_index + (high_index - low_index) // 2
    pivot = number_list[midpoint]

    # Then, initialize condition to exit partition loop to
    # be False so that the loop can start at least once.
    is_done = False

    # Loop until low_index and high_index
    # have met or crossed each other
    while not is_done:

        # These two inner while loops constantly updates
        # low_index and high_index so that the outer
        # while loop condition can be achieved.

        # Loop until value at low_index is greater or
        # equal to pivot so that lower elements remain
        # in the low partition.
        # Increments low_index to check next value.
        while number_list[low_index] < pivot:
            low_index += 1

        # Loop until value at high_index is less than
        # or equal to pivot so that higher elements
        # remain in the high partition.
        # Decrements high_index to check next value.
        while number_list[high_index] > pivot:
            high_index -= 1

        # If the low_index has met or crossed the high_index,
        # values are partitioned, and outer loop is done.
        if low_index >= high_index:
            is_done = True
        # Else, the elements at low_index and high_index
        # will be swapped so that the lower element can be
        # placed in the lower partition and vice versa.
        # This ensures that elements are in the correct
        # partitions
        else:
            # Swap values at low_index and high_index.
            temp = number_list[low_index]
            number_list[low_index] = number_list[high_index]
            number_list[high_index] = temp

            # Update low_index and high_index to match
            # the swapped change above.
            low_index += 1
            high_index -= 1

    # The updated high_index will be returned, which represents
    # the high index of the lower partition and the low+1 of
    # the higher partition.
    # Essentially, it acts as a new "midpoint" at the end.
    return high_index




def my_quicksort(number_list, low_index, high_index):
    """
    This user-defined function sorts a list utilizing
    the quicksort algorithm and the helper function partition()
    with a midpoint pivot. It recursively partitions the low and
    high parts as partition() will swap corresponding values until
    the list is sorted.
    Inputs: number_list - list of numbers
            low_index - lower index of number_list
            high_index - higher index of number_list
    Outputs: number_list - sorted list
    Note: The quicksort algorithm was chosen for its fast
    yet simple sorting capabilities with an average
    case runtime complexity of O(NlogN), which is
    particularly useful for sorting large datasets and
    applicable to the purpose of this assignment.
    """
    if high_index <= low_index:
        return number_list

    # Partition list
    high = partition(number_list, low_index, high_index)

    # Recursively sorts low partition
    my_quicksort(number_list, low_index, high)

    # Recursively sorts high partition
    my_quicksort(number_list, high+1, high_index)

    return number_list

def find_frequency(number, number_list):
    """
    This user-defined helper function finds the frequency
    of a number in number_list.
    Inputs: number - the number to be checked
            number_list - list of numbers
    Outputs: count - frequency of number in number_list
    """
    # Initialize frequency count to zero.
    count = 0

    # Loop through number_list and
    # count how many times the number
    # appears and return the final count.
    for item in number_list:
        if item == number:
            count += 1
    return count

def print_frequency_table(number_list):
    """
    This user-defined function prints the frequency table
    of numbers in number_list, utilizing the helper function
    find_frequency() to determine the frequency of each number.
    Inputs: keys - sorted set of all unique numbers in number_list
            number_list - list of numbers
    Outputs: None
    """
    # Create empty dictionary
    frequency_table = {}

    # Create a copy of the original list and sort
    # using my_quicksort().
    # Create a set of it to remove any duplicates
    # in order to define all unique key values.
    # Then, convert to a list and sort it so that
    # the keys can appear in ascending order since
    # sets are unordered collections.
    copy_of_list = list(number_list)
    sorted_list = my_quicksort(copy_of_list, 0, len(number_list) - 1)
    set_list = set(sorted_list)
    keys = my_quicksort(list(set_list), 0, len(set_list) - 1)

    print("ITEM FREQUENCY")

    # For each element in the keys set containing
    # unique numbers that appears in number_list,
    # the key will be the element, and the corresponding
    # value will be the frequency of the key.
    for key in keys:
        # Store corresponding frequency paired with the key.
        frequency_table[key] = find_frequency(key, number_list)
        # Print each key-value pair in the dictionary
        # with the format exemplified in testing specification.
        print(f"{key:<6} {str(frequency_table[key])}")

##### Program source ending. #####