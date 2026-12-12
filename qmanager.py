"""
Q Manager

Created 12 12 2026 to replace the old financial manager

Should have most of the same functionality, better interface (use tkinter)
Add function for checking paycheck information, including hours & calculating tax

Notes:
- add check (when sorting? or init?) that all stored values are in a valid account/budget
  - will need to add a new preset for old budgets/accounts?
"""

import tkinter as tk
import pandas
import datetime



class amount:
    def __init__(self, amt, is_cents):
        """
        amounts should always be stored as integers, not floats (more accurate)
        essentially stores the amount in cents
        need to display as dollars

        is_cents is bool: True means amt represents amount in cents (already int), 
          False means amt is amount in dollars (needs conversion to int)
        """
        if is_cents:
            self.amt = int(amt)
        else:
            self.amt = int(amt*100)
    def __str__(self):
        string_amt = str(self.amt)
        return string_amt[:-2] + string_amt[-2:]


class transaction:
    """each row of a csv is returned as a list of string elements
        columns are, in order: date,name,business,account,budget,amount
    """
    def __init__(self, row):#row is a list
        self.date = datetime.date(*(int(x) for x in row[0].split('-')))#stored as 8-digit str w/ hyphens in csv; convert to date object
        self.name = row[1]
        self.business = row[2]
        self.account = row[3]
        self.budget = row[4]
        self.amount = amount(row[5], False)#use amount class object
    def getDate(self):
        date = self.date
        return date
    def getName(self):
        name = self.name
        return name
    def getAccount(self):
        acct = self.account
        return acct
    def getBudget(self):
        budget = self.budget
        return budget
    def getAmount(self):
        amt = self.amount
        return amt
    def __str__(self):
        nameCT = len(str(self.name))
        acctCT = len(str(self.account))
        budgetCT = len(str(self.budget))

        return str(self.date) + "\t" + str(self.name) + (7 - nameCT//4)*"\t" + \
            str(self.account) + (2 - acctCT//4)*"\t" + str(self.budget) + (5 - budgetCT//4)*"\t" + \
            str(self.amount)


class gui:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Q Manager")

def loadTransactions(transactions_filepath):
    """Create list of transaction objects from filepath

    Args:
        transactions_filepath (str): filepath to the transactions_history csv file

    Returns:
        list: of transaction objects, from the csv contents
    """
    #open csv with pandas
    dataframe = pandas.read_csv(transactions_filepath, index_col=None)

    transactions = []
    for row in dataframe.itertuples(index=False):
        transactions.append(transaction(row))

    return transactions


def initializations():
    loadTransactions("test_transaction_history.csv")#debug - make this dynamic w/ presets
    window = gui()
    window.root.mainloop()

initializations()
