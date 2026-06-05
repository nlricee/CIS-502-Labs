#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 4 - "what if" Statistical Simulation
#  Application: Generating display of user's statistical simulation of lab scores.
#  Description: This program reads in an indeterminate number of lab scores
#               from the user at the keyboard to a list in order to determine the
#               variance, standard deviation, average, minimum, and if a "bump up"
#               score can be achieved by replacing the minimum with the bonus.
#  Testing Validation: Commented out copy of test run
#                      demonstrations in NatalieLuongLab4test.py
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  NatalieLuongLab4.py
#  Date: 02/16/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

##### Program source beginning. #####
import statistics
from functools import reduce


def avg_of_scores(*scores_list):
    """
    This user-defined function calculates
    and returns the average of the inputted
    lab scores from the user using the
    iter() method.
    Inputs: scores_list - list of user-inputted lab scores
    Outputs: average of the lab scores (double)
    """
    sum = 0
    iterator = iter(scores_list)
    for score in iterator:
        sum += score
    return sum / len(scores_list)



def print_bump_up(scores_list,low,bonus):
    """
    This user-defined function evaluates the
    user's current average lab score against
    the current minimum lab score. If the average
    is larger than the lowest, then a "bump up"
    can be achieved by replacing the minimum
    with the bonus score. The "bump up" points
    is calculated from the increased points between
    the current and new average lab scores.
    Inputs: scores_list - list of user-inputted lab scores
            low - user-inputted minimum lab score
            bonus - user-inputted bonus score
    Outputs: Display message on console
    Note: Because the assignment requirement specifies that
    the "bump up" will occur if the average is larger than
    the minimum, a negative "bump up" may occur if the bonus
    is lower than the minimum. Initial design was to include
    "if bonus > low" after "if avg > low", but to align with
    the program specifications, "if avg > low" is determined
    to be the only condition for a "bump up".
    """
    # First, the current average is evaluated.
    avg = avg_of_scores(*scores_list)
    # If average is greater than low, they can receive a bump up.
    if avg > low:
        # First, a copy of the current lab scores is made.
        new_scores_list = list(scores_list)
        # Then, the index of the minimum is found, and
        # it is replaced with the bonus score.
        index_of_low = scores_list.index(low)
        new_scores_list[index_of_low] = bonus
        # A new average is evaluated.
        new_avg = avg_of_scores(*new_scores_list)

        # Finally, the "bump up" projection is calculated
        # by the increased points from the current average
        # to the new average because this tells the user
        # how much the bonus score will benefit their overall
        # score. This result is reported along with how it
        # was achieved (replacing the minimum with the bonus).
        print("You can receive a bump up of", f"{new_avg-avg:.2f}", "points by replacing the minimum score",f"{low:.2f}","with the bonus score",f"{bonus:.2f}")




def display_statistical_simulation(lab_score_list, decimal_bonus):
    """
    This user-defined function
    displays statistical information for user
    (using statistics module and user-defined functions):
    List of scores entered, bonus score entered,
    variance, standard deviation, average, minimum,
    and the 'bump' projection from using the
    bonus lab score (if applicable).
    Inputs: lab_score_list - list of user-inputted lab scores
                decimal_bonus - user-inputted bonus score as a Decimal object
    Outputs: Display message on console
    """
    # Formats the list into a string similar to the assignment example.
    # (If not, the output will either include the quotation marks for each element or
    # it would look similar to [Decimal('0.1'), Decimal('0.2')]).
    print("Score(s) entered: [" + ", ".join(f"{x:.2f}" for x in lab_score_list) + "]")
    print("Bonus score entered:", f"{decimal_bonus:.2f}")

    # First, check if the list is empty.
    # If it is, each statistical information will be outputted as N/A.
    # This will avoid a thrown error in the console (from the statistics module).
    if len(lab_score_list) == 0:
        print("Average: N/A")
        print("Variance: N/A")
        print("Standard Deviation: N/A")
        print("Minimum: N/A")
    # If the list is not empty, statistical information is available.
    else:
        # Use user-defined function to determine avg_value.
        avg_value = avg_of_scores(*lab_score_list)
        # Use a reduction and lambda function to determine min value.
        min_value = reduce(lambda x, y: x if x < y else y, lab_score_list)
        print("Average: " + f"{avg_value:.2f}")

        # Prints variance and stdev if list length is at least 2
        # Else, StatisticsError will be thrown.
        if len(lab_score_list) >= 2:
            print("Variance: " + f"{(statistics.variance(lab_score_list)):.2f}")
            print("Standard Deviation: " + f"{(statistics.stdev(lab_score_list)):.2f}")
        else:
            print("Variance: N/A")
            print("Standard Deviation: N/A")

        # Print minimum and bump-up status
        print("Minimum: " + f"{min_value:.2f}")
        print_bump_up(lab_score_list,min_value,decimal_bonus)
    return

##### Program source ending. #####