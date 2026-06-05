#  Student Name:  Natalie Luong
#  Course: CIS 502 Applied Python Programming
#  Lab # 11 - Group Project: Researching Design Patterns
#  Application: Python Design Patterns - Creational Design Pattern
#  Description: Creational design patterns focuses on instantiation
#               rather than encapsulation. One example is a singleton,
#               which has a single instance that provides a global
#               access point.
#  Testing Validation: Commented out copy of test run demonstration
#                      after program source code.
#  Development Environment:  Anaconda
#  Version: Python 3.9.6
#  Solution File:  nllab11.py
#  Date: 04/28/26
#  Big Data Project of Interest:  Social Media Data Mining for User
#                                 Engagement Prediction (Video Algorithm
#                                 and Product Preferences)

import sqlite3

class DataBaseConnectionSingleton:
    """
    This class creates a single database connection
    based on the singleton design pattern.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        """
        This function creates a new instance of the singleton class.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._connect(*args, **kwargs)
        return cls._instance

    def _connect(self, db_path="mydb.db"):
        """
        This function opens a connection to the database.
        """
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()
        print("New connection created")

    def execute(self, query, params=()):
        """
        This function runs the queries against the database.
        """
        self.cursor.execute(query, params)
        self.connection.commit()
        return self.cursor.fetchall()


# Creates two database connection instance
db1 = DataBaseConnectionSingleton("mydb")
db2 = DataBaseConnectionSingleton("mydb")

# If true, this means they have the same database connection.
# So, there is only one instance.
print(db1 is db2)


'''
New connection created
True
'''