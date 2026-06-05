#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 10 - Metaclass Usage Application
#  Application: Interpolating camelCase into snake_case
#  Description: Using metaclasses and __prepare__() to allow
#               calling methods that use camelCase and snake_case
#               naming convention while performing the same function
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  nlcase_user.py
#  Date: 04/21/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)


from typing import Any
import inflection

class CaseInterpolationDict(dict):
    """
    This function performs the same basic functions
    as an ordinary dict type, but whenever it stores
    a new value, it saves it under the original key
    and the key converted to snake_case.
    Input: dict - dictionary subclass
    """
    def __setitem__(self, key: str, value: Any):
       super().__setitem__(key,value)
       super().__setitem__(inflection.underscore(key), value)

class CaseInterpolatedMeta(type):
    """
    This metaclass overrides the class namespace type
    """
    @classmethod
    def __prepare__(mcs, name, bases):
      return CaseInterpolationDict()

class User(metaclass=CaseInterpolatedMeta):
    """
    This function uses the CaseInterpolatedMeta metaclass
    to create a dummy class with a few methods that uses
    camelCase naming convention.
    """
    def __init__(self, firstName: str, lastName: str):
        self.firstName = firstName
        self.lastName = lastName


    def getDisplayName(self):
      return f"{self.firstName} {self.lastName}"

    def greetUser(self):
       return f"Hello {self.getDisplayName()}!"