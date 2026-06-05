##
#  CIS 502 Applied Python Programming
#  Lab # 9 - Object-Oriented Application
#  Application: Managing Customer Bank Accounts
#  Description: doctest for Account class
#               This program utilizes doctest and verbose
#               to run a series of test.
#               It creates an object from each class
#               (Account, SavingsAccount, CheckingAccount),
#               and tests each method and its attributes to
#               ensure inheritance functions as intended.
#               The first two accounts made account1 and account2
#               are provided by the assignment example.
#               account3 specifically tests adding interest to
#               SavingsAccount by invoking calculate_interest and
#               passing the returned interest value to deposit into
#               the savings account.
#               The last few accounts (4-7) creates a CheckingAccount
#               object to test that the overridden methods deposit()
#               and withdraw() inherits the superclass methods correctly
#               and only apply the transaction fee when transactions are
#               successful (no errors).
#  Development Environment:  anaconda
#  Version:  Python 3.9.6
#  File:  nlaccountdoctest.py
#  Date:  4/15/25
##

"""Account class definition."""
from decimal import Decimal

'''--------ACCOUNT CLASS TESTING---------'''

class Account:
    """Account class for demonstrating doctest."""

    def __init__(self, name, balance):
        """Initialize an Account object.

        >>> account1 = Account('John Green', Decimal('50.00'))
        >>> account1.name
        'John Green'
        >>> account1.balance
        Decimal('50.00')

        The balance argument must be greater than or equal to 0.
        >>> account2 = Account('John Green', Decimal('-50.00'))
        Traceback (most recent call last):
            ...
        ValueError: Initial balance must be >= to 0.00.
        """

        # if balance is less than 0.00, raise an exception
        if balance < Decimal('0.00'):
            raise ValueError('Initial balance must be >= to 0.00.')

        self._name = name
        self._balance = balance

    @property
    def name(self):
        return self._name

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        """Deposit money to the account."""

        # if amount is less than 0.00, raise an exception
        if amount < Decimal('0.00'):
            raise ValueError('amount must be positive.')

        self._balance += amount

    def withdraw(self, amount):
        """Withdraw money from the account."""

        # if amount is greater than balance, raise an exception
        if amount > self.balance:
            raise ValueError('amount must be <= to balance.')
        elif amount < Decimal('0.00'):
            raise ValueError('amount must be positive.')

        self._balance -= amount


'''--------SAVINGS ACCOUNT CLASS TESTING---------'''

class SavingsAccount(Account):
    """SavingsAccount class definition."""
    def __init__(self, name, balance, interest_rate):
        """
        Initialize a SavingsAccount object.
        Includes data attribute interest_rate
        indicating the interest rate.

        >>> account3 = SavingsAccount('John Green', Decimal('50.00'), 1)
        >>> account3.name
        'John Green'
        >>> account3.balance
        Decimal('50.00')
        >>> account3.interest_rate
        0.01
        >>> account3.calculate_interest()
        Decimal('0.5')
        >>> account3.deposit(account3.calculate_interest())
        >>> account3.balance
        Decimal('50.50')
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




'''--------CHECKING ACCOUNT CLASS TESTING---------'''

class CheckingAccount(Account):
    """CheckingAccount class definition."""
    def __init__(self, name, balance, transaction_fee):
        """
        Initialize a CheckingAccount object.
        Includes a Decimal data attribute that
        represents the fee charged per transaction.

        >>> account4 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))
        >>> account4.name
        'John Green'
        >>> account4.balance
        Decimal('50.00')
        >>> account4.transaction_fee
        Decimal('3.00')
        >>> account4.deposit(Decimal('10.00'))
        >>> account4.balance
        Decimal('57.00')
        >>> account4.withdraw(Decimal('10.00'))
        >>> account4.balance
        Decimal('44.00')



        >>> account5 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))

        The deposit argument must be greater than or equal to 0.
        >>> account5.deposit(Decimal('-10.00'))
        Traceback (most recent call last):
            ...
        ValueError: amount must be positive.
        >>> account5.balance
        Decimal('50.00')


        >>> account6 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))

        The withdraw argument must be less than or equal to balance.
        >>> account6.withdraw(Decimal('100.00'))
        Traceback (most recent call last):
            ...
        ValueError: amount must be <= to balance.
        >>> account6.balance
        Decimal('50.00')



        >>> account7 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))

        The withdraw argument must be greater than or equal to 0.
        >>> account7.withdraw(Decimal('-100.00'))
        Traceback (most recent call last):
            ...
        ValueError: amount must be positive.
        >>> account7.balance
        Decimal('50.00')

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
        Inputs: amount - amount to be deposited into CheckingAccount balance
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
        Inputs: amount - amount to be withdrawn from CheckingAccount balance
        Outputs: None
        """
        super().withdraw(amount)
        self._balance -= self._transaction_fee





if __name__ == '__main__':
    import doctest

    doctest.testmod(verbose=True)
'''
Trying:
    account1 = Account('John Green', Decimal('50.00'))
Expecting nothing
ok
Trying:
    account1.name
Expecting:
    'John Green'
ok
Trying:
    account1.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account2 = Account('John Green', Decimal('-50.00'))
Expecting:
    Traceback (most recent call last):
        ...
    ValueError: Initial balance must be >= to 0.00.
ok
Trying:
    account4 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))
Expecting nothing
ok
Trying:
    account4.name
Expecting:
    'John Green'
ok
Trying:
    account4.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account4.transaction_fee
Expecting:
    Decimal('3.00')
ok
Trying:
    account4.deposit(Decimal('10.00'))
Expecting nothing
ok
Trying:
    account4.balance
Expecting:
    Decimal('57.00')
ok
Trying:
    account4.withdraw(Decimal('10.00'))
Expecting nothing
ok
Trying:
    account4.balance
Expecting:
    Decimal('44.00')
ok
Trying:
    account5 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))
Expecting nothing
ok
Trying:
    account5.deposit(Decimal('-10.00'))
Expecting:
    Traceback (most recent call last):
        ...
    ValueError: amount must be positive.
ok
Trying:
    account5.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account6 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))
Expecting nothing
ok
Trying:
    account6.withdraw(Decimal('100.00'))
Expecting:
    Traceback (most recent call last):
        ...
    ValueError: amount must be <= to balance.
ok
Trying:
    account6.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account7 = CheckingAccount('John Green', Decimal('50.00'), Decimal('3.00'))
Expecting nothing
ok
Trying:
    account7.withdraw(Decimal('-100.00'))
Expecting:
    Traceback (most recent call last):
        ...
    ValueError: amount must be positive.
ok
Trying:
    account7.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account3 = SavingsAccount('John Green', Decimal('50.00'), 1)
Expecting nothing
ok
Trying:
    account3.name
Expecting:
    'John Green'
ok
Trying:
    account3.balance
Expecting:
    Decimal('50.00')
ok
Trying:
    account3.interest_rate
Expecting:
    0.01
ok
Trying:
    account3.calculate_interest()
Expecting:
    Decimal('0.5')
ok
Trying:
    account3.deposit(account3.calculate_interest())
Expecting nothing
ok
Trying:
    account3.balance
Expecting:
    Decimal('50.50')
ok
13 items had no tests:
    nlaccountdoctest
    nlaccountdoctest.Account
    nlaccountdoctest.Account.balance
    nlaccountdoctest.Account.deposit
    nlaccountdoctest.Account.name
    nlaccountdoctest.Account.withdraw
    nlaccountdoctest.CheckingAccount
    nlaccountdoctest.CheckingAccount.deposit
    nlaccountdoctest.CheckingAccount.transaction_fee
    nlaccountdoctest.CheckingAccount.withdraw
    nlaccountdoctest.SavingsAccount
    nlaccountdoctest.SavingsAccount.calculate_interest
    nlaccountdoctest.SavingsAccount.interest_rate
3 items passed all tests:
   4 tests in nlaccountdoctest.Account.__init__
  17 tests in nlaccountdoctest.CheckingAccount.__init__
   7 tests in nlaccountdoctest.SavingsAccount.__init__
28 tests in 16 items.
28 passed and 0 failed.
Test passed.
'''