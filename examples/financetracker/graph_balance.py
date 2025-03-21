from autosynth import synth, synth_start, synthdepend, specifies, group, setConfig
setConfig("autosynth.json")
from finance import ExpenseCategory, ExpenseTracker, display_money
import matplotlib.pyplot as plt
from datetime import datetime
from datetime import timedelta


@synth()
@group("fin-a")
@synthdepend("fin-a", plt, datetime, timedelta)
def graph_balance(tracker: ExpenseTracker, start_date: str, end_date: str):
    """
    Given an ExpenseTracker object, plot the change in account balance in the given period. use matplotlib to do this

    """




synth_start()
if __name__ == "__main__":
    tracker = ExpenseTracker(0)
    tracker.report_earning("2024-01-01", 100)
    tracker.purchase("2024-01-02", 70, expense_category=ExpenseCategory.PERSONAL)
    tracker.report_earning("2024-01-03", 200)
    tracker.purchase("2024-01-04", 150, expense_category=ExpenseCategory.BUSINESS)
    #print(tracker.any_overspend())

    graph_balance(tracker, "2024-01-01", "2024-01-31") #comment this line if you don't want it to display the graph