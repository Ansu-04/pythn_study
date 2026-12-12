pin = 1
Ac = 1
bal = 20000

class Account:
    def bal_enq(self):
        print(f"Your Balance is {bal}")
    
    def deposit(self):
        amt = int(input("Enter Amt To Deposit"))
        self.bal = bal + amt
        print(f"Your Amount Deposited Successfully! \nYour balance is {self.bal}")
        f = open("bank_statement(practice).txt","a")
        f.write(f"You Deposited Rs {amt} and Your balance is {self.bal}\n")

    def withdraw(other):
        amt = int(input("Enter Amt To Withdraw"))
        other.bal = bal - amt
        print(f"Amount Withdrawn Successfully! \nYour Remaining Balance is {other.bal}")
        f = open("bank_statement(practice).txt","a")
        f.write(f"You Have Withdrawn Rs {amt} and Your balance is {other.bal}\n")
                    
    def mini_statement(self):
        f = open("bank_statement(practice).txt","r")
        print(f.read())

v1=Account()

user_pin = int(input("Enter Pin :"))
while user_pin != pin:
    user_pin = int(input("Enter Pin :"))
user_ac = int(input("Enter Your Account Number :"))
while user_ac != Ac:
    user_ac = int(input("Enter Your Account Number :"))

print('''   MENU
Press 1 For Balance Enquiry
Press 2 For Deposit
Press 3 For Withdrawal
Press 4 For Mini Statement
Press 5 For Exit ''')
user = int(input("Enter No."))
match user:
    case 1:
        v1.bal_enq()
    case 2:
        v1.deposit()
    case 3:
        v1.withdraw()
    case 4:
        v1.mini_statement()
    case 5:
        print("Thank You For Using Our Service")







