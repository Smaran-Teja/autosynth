import unittest
from autosynth import group, synth, synth_start, synthdepend, specifies
from enum import Enum
from datetime import datetime, timedelta

@group("fin-a")
class ExpenseCategory(Enum):
    BUSINESS = 1
    PERSONAL = 2
    MISC = 3


@synth(num_tries=3, cache=False) 
@group("fin-a")
@synthdepend("fin-a", datetime, timedelta)
class ExpenseTracker:
    '''
    Expenses tracker that keeps track of user spending and earnings. Allows user to make purchases and report gains.


    >>> tracker = ExpenseTracker(0)
    >>> tracker.report_earning("2024-01-01", 100) 
    >>> print(tracker.total_gains())
    100
    >>> print(tracker.balance("2024-01-01"))
    100
    >>> tracker.purchase("2024-01-02", 70, expense_category = ExpenseCategory.PERSONAL)
    >>> print(tracker.total_expenses())
    70
    >>> print(tracker.total_gains())
    30

    >>> tracker.report_earning("2024-01-15", 4500)
    >>> tracker.purchase("2024-01-16", 500, expense_category = ExpenseCategory.PERSONAL)
    >>> tracker.report_earning("2024-01-20", 4500)
    >>> tracker.purchase("2024-01-21", 1000)
    >>> tracker.report_earning("2024-01-30", 423)
    >>> tracker.purchase("2024-01-31", 700, expense_category = ExpenseCategory.BUSINESS)

    >>> tracker.total_expenditure_between("2024-01-01", "2024-01-31")
    2270
    >>> tracker.total_gains_between("2024-01-01", "2024-01-31")
    7253
    >>> tracker.balance("2024-01-31")
    7253
    >>> tracker.total_expenditure_between("2024-01-01", "2024-01-16")
    570
    >>> tracker.total_gains_between("2024-01-01", "2024-01-20")
    8530
    >>> tracker.total_expenses()
    2270
    >>> tracker.expenses_in(ExpenseCategory.MISC)
    1000
    >>> tracker.expenses_in(ExpenseCategory.BUSINESS)
    700
    >>> tracker.expenses_in(ExpenseCategory.PERSONAL)
    570
    >>> tracker.any_overspend()
    False
    >>> tracker.purchase("2024-02-01", 10000, expense_category = ExpenseCategory.BUSINESS)
    >>> tracker.any_overspend() 
    True
    >>> tracker.report_earning("2024-02-02", 11000)
    >>> tracker.any_overspend() 
    True

    '''

    def __init__(self, starting_bal: float):
        '''
        initializes this object as required using necessary variables
        '''
    

    def report_earning(self, date: str, amount: float):
        """
        Records the earning by converting the given date in "YYYY-MM-DD" form into a date object
        """
    
    def purchase(self, date: str, amount: float, expense_category: ExpenseCategory = ExpenseCategory.MISC):
        """
        Records the purchase by converting the given date in "YYYY-MM-DD" form into a date object. Records category of expense
        """

    
    def expenses_in(self, category: ExpenseCategory):
        """
        Total expenditure in given category. 
        """

    def total_expenses(self):
        """
        the sum of all expenses
        """
    
    def total_gains(self):
        """
        the sum of all earnings, minus all expenses
        """
    

    def total_gains_between(self, start_date: str, end_date: str):
        """
        Calculates the total earning minus total spending between the 2 given dates, inclusive. 
        Starting balance should NEVER be included.
        """

    def total_expenditure_between(self, start_date: str, end_date: str):
        """
        Calculates the total purchase value between the 2 given dates, inclusive
        """

    def balance(self, date: str):
        """
        returns the balance of the account at the end of given date. 
        Transactions made during the day should be reflected.
        Starting balance included.
        """
    
    def any_overspend(self):
        """
        Returns if at any point more money has been spent than earned, since first transaction beginning.
        Starting balance ignored.
        """
    

    def interest_accrued(self, start_date: str, end_date:str, apy: float):
        """
        Returns the total amount of interest accrued during the provided period, 
        provided apy% of appreciation annually.

        Should account for new earnings and purchases during provided period (daily interest).
        Includes starting balance.
        """


@synth(num_tries=3, cache=False)
@group("fin-a")
@synthdepend("fin-a", datetime, timedelta)
def display_money(tracker):
    '''
    Given an ExpenseTracker object, display the account balance at the end of each day.
    
    >>> tracker=ExpenseTracker(100)
    >>> tracker.report_earning("2024-01-01", 100)
    >>> tracker.purchase("2024-01-02", 70, expense_category=ExpenseCategory.PERSONAL)
    >>> tracker.report_earning("2024-01-03", 200)
    >>> tracker.purchase("2024-01-04", 150, expense_category=ExpenseCategory.BUSINESS)

    >>> print(display_money(tracker))
    2024-01-01: 200
    2024-01-02: 130
    2024-01-03: 330
    2024-01-04: 180
    '''




@specifies("ExpenseTracker")
class TestExpenseTracker(unittest.TestCase):
    ''' 
    Test class for Expense Tracker 
    '''
    def setUp(self):
        self.tracker = ExpenseTracker(0)
        return super().setUp()
    
    def test_simple(self):
        self.tracker.report_earning("2024-01-01", 100)
        self.assertEqual(self.tracker.total_gains(), 100)
        self.assertEqual(self.tracker.balance("2024-01-01"), 100)

        self.tracker.purchase("2024-01-02", 70, expense_category = ExpenseCategory.PERSONAL)
        self.assertEqual(self.tracker.total_expenses(), 70)
        self.assertEqual(self.tracker.total_gains(), 30)


synth_start()


if (__name__ == "__main__"):
    tracker = ExpenseTracker(0)
    tracker.report_earning("2024-01-01", 100)
    tracker.purchase("2024-01-02", 70, expense_category=ExpenseCategory.PERSONAL)
    tracker.report_earning("2024-01-03", 200)
    tracker.purchase("2024-01-04", 150, expense_category=ExpenseCategory.BUSINESS)
    #display_money(tracker)
    print(tracker.interest_accrued ("2024-01-01", "2024-01-31", 4.5))





