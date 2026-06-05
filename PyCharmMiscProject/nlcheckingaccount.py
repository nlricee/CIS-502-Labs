##
#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 9 - Object-Oriented Application
#  Application: Managing Customer Bank Accounts
#  Description:  Checking Account Class Definition
#                This program defines the CheckingAccount class, intended
#                to mimic the basic functionality of a bank checking account.
#                This type of account does not earn interest, but it charges a
#                fee per transaction (depositing and withdrawing from account).
#  Development Environment: anaconda
#  Version:  Python 3.9.6
#  File:  nlcheckingaccount.py
#  Date:  4/15/25
##

"""CheckingAccount class definition."""
from decimal import Decimal
from nlaccount import Account

class CheckingAccount(Account):
    """CheckingAccount class definition."""
    def __init__(self, name, balance, transaction_fee):
        """
        Initialize a CheckingAccount object.
        Includes a Decimal data attribute that
        represents the fee charged per transaction.
        """
        super().__init__(name, balance)
        self._transaction_fee = Decimal(transaction_fee)

    @property
    def transaction_fee(self):
        return self._transaction_fee

    def deposit(self, amount):
        """
        This function overrides the deposit
        method from the Account class.
        When deposit is successful (error is not raised),
        the super method will deposit the original amount,
        and in this overridden method,  a transaction fee
        will be subtracted from the balance.
        Inputs: amount - Decimal object representing the
                         amount to be deposited into
                         CheckingAccount balance
        Outputs: None
        """
        super().deposit(amount)
        self._balance -= self._transaction_fee

    def withdraw(self, amount):
        """
        This function overrides the withdraw
        method from the Account class.
        When withdraw is successful (error is not raised),
        the super method will withdraw the original amount,
        and in this overridden method, a transaction fee
        will be subtracted from the balance.
        Inputs: amount - Decimal object representing the
                         amount to be withdrawn from
                         CheckingAccount balance
        Outputs: None
        """
        super().withdraw(amount)
        self._balance -= self._transaction_fee
