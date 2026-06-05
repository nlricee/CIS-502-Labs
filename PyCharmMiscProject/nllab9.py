##
#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 9 - Object-Oriented Application
#  Application: Managing Customer Bank Accounts
#  Description: Commented out test run validation for doctest
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  nllab9.py
#  Date: 04/15/26
#  Big Data Project of Interest:  Social Media Data Mining for User Engagement Prediction (Video Algorithm and Product Preferences)


from decimal import Decimal
from nlaccount import Account
from nlsavingsaccount import SavingsAccount
from nlcheckingaccount import CheckingAccount

def main():
    account_test = Account('Bill Gates', Decimal('1024.00'))
    print("Account Object Test: Original Balance")
    print(account_test.balance)

    account_test.deposit(Decimal('50.00'))
    print("Account Object Test: New Balance (EXPECTED: Decimal('1074.00')")
    print(account_test.balance)

    account_test.withdraw(Decimal('100.50'))
    print("Account Object Test: Withdraw Balance (EXPECTED: Decimal('973.50')")
    print(account_test.balance)

    checking_account_test = CheckingAccount('Isaac Newton', Decimal('6023.00'), Decimal('3.00'))
    print("Checking Account Object Test: Original Balance")
    print(checking_account_test.balance)

    checking_account_test.deposit(Decimal('50.00'))
    print("Checking Account Object Test: New Balance (EXPECTED: Decimal('6070.00')")
    print(checking_account_test.balance)

    checking_account_test.withdraw(Decimal('1000.50'))
    print("Checking Account Object Test: New Balance (EXPECTED: Decimal('5066.50')")
    print(checking_account_test.balance)


if __name__ == "__main__":
    main()


# copy of main() test run with Account an CheckingAccount objects
'''
Account Object Test: Original Balance
1024.00
Account Object Test: New Balance (EXPECTED: Decimal('1074.00')
1074.00
Account Object Test: Withdraw Balance (EXPECTED: Decimal('973.50')
973.50
Checking Account Object Test: Original Balance
6023.00
Checking Account Object Test: New Balance (EXPECTED: Decimal('6070.00')
6070.00
Checking Account Object Test: New Balance (EXPECTED: Decimal('5066.50')
5066.50
'''


# copy of docset test run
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