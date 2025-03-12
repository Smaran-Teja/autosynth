from synth.examples.projects.financetracker.finance import ExpenseCategory, ExpenseTracker, display_money
from synth.lib.synth import synth, synth_start, synthdepend, specifies

@synth()
@synthdepend("fin-a")
def graph_balance(tracker: ExpenseTracker, start_date: str, end_date: str):
    """
    Given an ExpenseTracker object, plot the change in account balance in the given period. use matplotlib to do this

    """


synth_start(globals())

if __name__ == "__main__":
    tracker = ExpenseTracker(0)
    tracker.report_earning("2024-01-01", 100)
    tracker.purchase("2024-01-02", 70, expense_category=ExpenseCategory.PERSONAL)
    tracker.report_earning("2024-01-03", 200)
    tracker.purchase("2024-01-04", 150, expense_category=ExpenseCategory.BUSINESS)


    graph_balance(tracker, "2024-01-01", "2024-01-31") #comment this line if you don't want it to run