import utils
from utils import transactions

def deposit ():
    amount = float(input("Enter Amount to Deposit in rupees:"))
    global balance
    utils.balance = utils.balance + amount
    transactions.append(f"Deposited : Rupees{amount}")
    print("Deposit Successful!")
