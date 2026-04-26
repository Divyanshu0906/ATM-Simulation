import utils
from utils import transactions, balance

def withdraw():
    global balance
    print(f"Cureent Balance: rupees{utils.balance}")
    amount = float(input("Enter amount of Withdraw: rupees"))

    if amount >= utils.balance:
        print("Insufficient Balance!")
    elif amount <= 0:
            print("Please enter a positive amount.")    

    else:
        utils.balance -= amount
        transactions.append(f"Withdraw: Rupees{amount}")
        print("Withdrawal Successfully!")

