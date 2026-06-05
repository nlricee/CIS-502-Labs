#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 3 - Generating Mathematical Sequences
#  Application: Test hailstone sequence.
#  Description: This program iterates to generate two program
#               test runs in one execution:
#               test run one (start: 7, sequence length: 10)
#               and test run two (start: 7, sequence length: 20).
#               The actual display printed by the source solution
#               file will be printed. Then, the expected outputs
#               from each test run will be generated at the end.
#  Testing Validation: Commented out copy of test run demonstrations
#                      after program source.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab3test.py
#  Date: 02/10/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement
#                                 Prediction (Video Algorithm and Product Preferences)



##### Program test beginning. #####
import NatalieLuongLab3


# Main function that generates two test runs.
def main():
    # Iterates two times to generate two test runs:
    # test run one (start: 7, sequence length: 10)
    # and test run two (start: 7, sequence length: 20).
    for i in range(1,3):
        # Label the test run start and inputs (start and sequence length).
        print('TEST', i, 'START')
        print('start: 7, sequence length:', 10*i)

        # Call main function from source solution file.
        NatalieLuongLab3.main()

        # Label the test run end.
        print('TEST', i, 'END\n')

    # Display expected output for test run one.
    print('\nTEST 1 EXPECTED:')
    print('Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20]')
    print('Minimum: 7')
    print('Maximum: 52')

    # Display expected output for test run two.
    print('\nTEST 2 EXPECTED:')
    print('Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1, 4, 2, 1]')
    print('Minimum: 1')
    print('Maximum: 52')

# Call to main.
if __name__ == '__main__':
    main()


##### Program test ending. #####

'''
TEST 1 START
start: 7, sequence length: 10
Enter a starting value (positive non-zero integer): 7
Enter a length (positive non-zero integer): 10
Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20]
Minimum:  7
Maximum:  52
TEST 1 END

TEST 2 START
start: 7, sequence length: 20
Enter a starting value (positive non-zero integer): 7
Enter a length (positive non-zero integer): 20
Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1, 4, 2, 1]
Minimum:  1
Maximum:  52
TEST 2 END


TEST 1 EXPECTED:
Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20]
Minimum: 7
Maximum: 52

TEST 2 EXPECTED:
Hailstone Sequence: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1, 4, 2, 1]
Minimum: 1
Maximum: 52
'''

'''
In the longer length test run, I noticed that 
the sequence eventually reaches the value 1.
Once it reaches 1, the longer length test run will 
repeatedly print 4, 2, 1 because of the Hailstone sequence rules.
Specifically, since 1 is odd, (3x+1) will apply 
to generate the value 4. Since 4 is even, (x/2)
will apply to generate the value 2. Then, (x/2)
will apply to 2 to generate the value 1. This cycle 
will continuously repeat, and if we increase the
length value, the cycle will persist.
'''