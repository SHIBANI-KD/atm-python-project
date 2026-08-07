import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

import datetime
import getpass
def line():
    print("-"*30)
def load_pin():
    try:
        with open("pin.txt","r")as f:
            return f.read().strip()
    except FileNotFoundError:
        return "0707"
def check_pin():
    saved_pin=load_pin()
    attempts=0  #to count wrong attempts
    while (attempts<3):  #allow max 3 attempts
        atm_pin=input("ENTER PIN: ")
        if(atm_pin==saved_pin):
            print("CORRECT PIN")
            line()
            return True
        else:
            attempts+=1   #increase wrong attempts
            print("WRONG PIN")
            print("attempts left:",3-attempts)
    line()
    print("Too many failed attempts")
    return False
if not check_pin():
    exit()

def change_pin():
    current_pin=getpass.getpass("Enter current PIN:")
    saved_pin=load_pin()
    if current_pin != saved_pin:
        print("Incorrect current PIN")
        return
    new_pin=getpass.getpass("Enter new PIN:")
    confirm_pin=getpass.getpass("Confirm new PIN:")
    if len(new_pin)!=4 or not new_pin.isdigit():
        print("PIN must be 4 digits")
    elif new_pin!=confirm_pin:
        print("PIN mismatch")
    else:
        save_pin(new_pin)
        print("PIN changed successfully")
def save_pin(new_pin):
    with open("pin.txt","w")as f:
        f.write(new_pin)

def load_balance():
    try:   #try read balance from file
        with open("acc_balance.txt","r") as f:
            return int(f.read().strip())
    except FileNotFoundError:   #if file doesn't exist,start with default balance
        return 1000
def save_balance(balance):
    with open("acc_balance.txt","w") as f:
        f.write(str(balance))
def load_transactions():
    try:
        with open("transactions.txt","r") as f:
            return f.read().splitlines()
    except FileNotFoundError: 
        return []   
def save_transaction(entry):
    with open("transactions.txt","a")as f:
        f.write(entry + "\n")
balance=load_balance()
def mini_statement():
    data=load_transactions()
    print("\nLast Transactions:")
    line()
    if not data:
        print("No Transactions yet")
    else:
        for entry in data[-5:]:
            print(entry)

while True:
    print("\n=== ATM MENU ===")
    line()
    print("1.Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction history")
    print("5. Change PIN")
    print("6. Mini Statement")
    print("7. EXIT")
    try:
        choice=int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
#choice 1
    if(choice==1):
        balance=load_balance()
        print("\nYour balance: ", balance)
#choice 2
    elif(choice==2):
        balance = load_balance() 
        try:
            amount=int(input("enter amount to deposit: "))
        except ValueError:
            print("invalid amount.Enter number only.")
            continue
        if (amount>0):
            time=datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            balance+=amount
            save_balance(balance)
            entry=(f"{time} | Deposited {amount} | Balance:{balance}")
            save_transaction(entry)
            line()
            print("DEPOSIT SUCCESSFUL.")
            print("new balance: ",balance)
            line()
            
        else:
            print("invalid amount")
#choice 3
    elif(choice==3):
        balance = load_balance() 
        try:
            amount=int(input("enter amount to withdraw: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if(amount<=0):
            print("invalid amount")
        elif(amount<=balance):
            time=datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
            balance-=amount
            save_balance(balance)
            entry=f"{time} | Withdrawn {amount} | Balance: {balance}"
            save_transaction(entry)
            line()
            print("WITHDRAWAL SUCCESSFUL")
            print("your balance : ",balance) 
            line()
        else:
            line()
            print("Insufficient Balance")
            print("WITHDRAWAL FAILED")
            line()
#choice 4
    elif(choice==4):
        print("\nTRANSACTION HISTORY:")
        line()
        data=load_transactions()
        if not data:
            print("No Transactions yet")
        else:
            for el in data:
                print(el)
#choice 5
    elif(choice==5):
        change_pin()
#choice 6
    elif(choice==6):
        mini_statement()
#choice 7
    elif(choice==7):
        line()
        print("THANK YOU FOR USING ATM")
        line()
        break
    else:
        print("invalid input")