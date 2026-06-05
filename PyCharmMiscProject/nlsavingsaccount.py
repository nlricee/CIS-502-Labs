##
#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 9 - Object-Oriented Application
#  Application: Managing Customer Bank Accounts
#  Description:  Savings Account Class Definition
#
#  Development Environment: anaconda
#  Version:  Python 3.9.6
#  File:  nlsavingsaccount.py
#  Date:  4/15/25
##

"""SavingsAccount class definition."""
from decimal import Decimal
from nlaccount import Account


class SavingsAccount(Account):
    """SavingsAccount class definition."""

    def __init__(self, name, balance, interest_rate):
        """
        Initialize a SavingsAccount object.
        Includes data attribute interest_rate
        indicating the interest rate.
        The argument interest_rate is assumed to be
        a percentage, so the attribute interest_rate
        is converted into a decimal before it can be used
        in calculate_interest().
        """
        super().__init__(name, balance)
        self._interest_rate = interest_rate / 100

    @property
    def interest_rate(self):
        return self._interest_rate

    def calculate_interest(self):
        """
        Calculate the savings account interest amount by
        multiplying the interest rate by the account balance.
        Returns Decimal object.
        """
        return Decimal((float(self._balance) * self._interest_rate))
