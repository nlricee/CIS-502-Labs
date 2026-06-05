#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 8 - Working with CSV Files
#  Application: Using the Python Standard Library csv module be able
#               to generate a csv student records file, read the csv
#               records file and create a grade report.
#  Description: This program reads and writes student data with components
#               first name, last name, and three exam grades into a csv file,
#               validates the exam grades to be of float or integer data type,
#               and displays the csv file data in tabular format. Additionally,
#               a grade report is created to display each student's average to
#               the right of that student's row and the class average for each
#               exam below that exam's column. The "nlgrades.csv" file will
#               contain three entries from the assignment example and three
#               additional test case entries.
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab8.py
#  Date: 03/24/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)



##### Program source beginning. #####

import csv

def write_exams_to_csv(filename = "nlgrades.csv"):
    """
    This function takes in student data with components
    first_name, last_name, first_grade, second_grade, third_grade,
    validates the inputs, and appends it the csv file "nlgrades.csv".
    Inputs: None
    Outputs: None
    """

    # Initialize values before looping
    is_done = True
    first_grade = 0
    second_grade = 0
    third_grade = 0

    # Open "nlgrades.csv" file to append values.
    # This preserves current data in the file,
    # and appends new items instead of overwriting
    # the file.
    with open(filename, "a") as csvfile:

        # Create writer to write rows of data.
        writer = csv.writer(csvfile)

        # Loop until user is done.
        while is_done:

            # Get inputs for student data components.
            first_name = input("Enter student first name: ")
            last_name = input("Enter student last name: ")
            first_grade_input = input("Enter first grade: ")
            second_grade_input = input("Enter second grade: ")
            third_grade_input = input("Enter third grade: ")

            # First, try to convert grade inputs
            # into a float data type to ensure that
            # it can be used to calculate an average
            # later on.
            try:
                # Convert to float type.
                first_grade = float(first_grade_input)
                second_grade = float(second_grade_input)
                third_grade = float(third_grade_input)

                # Store all student data components in a list.
                student_data = [first_name, last_name, first_grade, second_grade, third_grade]

                # Write the row of data into the csv file.
                writer.writerow(student_data)

                # Ask user to continue adding or exit.
                status = input('Enter anything to add more student data or type \'done\' to exit:')

                # If the user is done, the loop will exit.
                if status.lower() == 'done':
                    break

            # If the grade inputs cannot be converted
            # into a float data type, the error will be
            # caught, and the user will be reprompted
            # to enter valid inputs.
            except ValueError:
                print("Please enter a valid number for grades.")



def display_grade_report(filename = "nlgrades.csv"):
    """
    This function reads the csv file "nlgrades.csv" and creates
    a grade report that displays student data (names, grades,
    and average) and the class average for each exam in tabular
    format.
    Inputs: filename - name of the csv file (default to nlgrades.csv)
    Outputs: None
    """

    # Open "nlgrades.csv" file to read each row.
    with open(filename, "r", newline='') as grade_report_file:

        # First, the column headers will be displayed.
        print(f'{"First Name":<15}{"Last Name":<15}{"First Exam":<15}{"Second Exam":<15}{"Third Exam":<15}{"Average":<10}')

        # Reader is created in order to read each line.
        reader = csv.reader(grade_report_file)

        # Sums for each exam are initialized
        # in order for student averages to be
        # calculated later on.
        first_sum = 0
        second_sum = 0
        third_sum = 0

        # The number of students will also
        # be initialized and counted in order
        # to calculate the class average for
        # each exam later on.
        count_students = 0

        # Loop through each row in the file.
        for row in reader:

            # Take all the components separated by commas
            # in each row that represents one student data.
            first_name, last_name, first_grade, second_grade, third_grade = row

            # Calculate and round the respective student
            # grade average in order to neatly display
            # the data in the end.
            average = (float(first_grade) + float(second_grade) + float(third_grade)) / 3
            rounded_average = round(average, 2)

            # Add each exam grade to the respective
            # sum and increment count_students to calculate
            # the class average exam grades later on.
            first_sum += float(first_grade)
            second_sum += float(second_grade)
            third_sum += float(third_grade)
            count_students += 1

            # Print the student data row in a neat tabular format.
            print(f'{first_name:<15}{last_name:<15}{first_grade:<15}{second_grade:<15}{third_grade:<15}{rounded_average:<10}')

        # After all student data is printed,
        # calculate and round the averages of each
        # exam grades.
        # Then, the class average grades are displayed
        # neatly at the last row so that each average
        # aligns with the respective exam grade columns
        # to maintain the tabular format.
        rounded_first_sum_average = round(first_sum / count_students, 2)
        rounded_second_sum_average = round(second_sum / count_students, 2)
        rounded_third_sum_average = round(third_sum / count_students, 2)
        print(f'{"Class Average":<30}{rounded_first_sum_average:<15}{rounded_second_sum_average:<15}{rounded_third_sum_average:<15}')



def main():
    """
    This main function calls two user-defined functions:
    write_exams_to_csv() and display_grade_report().
    The first function is called in order to receive data
    input into the csv file "nlgrades.csv" and to ensure
    the grade inputs are of float or integer data type.
    The second function is called in order to display
    student data from the csv file "nlgrades.csv" as well
    as the class average for each exam in tabular format.
    Inputs: None
    Outputs: None
    """

    # Calls user-defined functions above.
    write_exams_to_csv()
    display_grade_report()

# Call to main.
if '__main__' == __name__:
    main()

##### Program source ending. #####

'''
First Name     Last Name      First Exam     Second Exam    Third Exam     Average   
Bob            Jones          86.0           75.0           84.0           81.67     
Sue            Smith          99.0           77.0           88.0           88.0      
Karen          Doe            83.0           88.0           92.0           87.67     
Natalie        Luong          100.0          100.0          100.0          100.0     
Aadarsh        Joshi          100.0          100.0          100.0          100.0     
Michael        Poniente       100.0          100.0          100.0          100.0     
Class Average                 94.67          90.0           94.0           
'''