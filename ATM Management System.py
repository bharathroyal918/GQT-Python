# ATM Management System

import time
class ATM:
    accountNumber = 998877
    password = 12345


    def Validate(self,a,b):

        if a==self.accountNumber and b==self.password:
            print("Login successful")
        else:
            print("Invalid account number or password... Try again")
            exit()
    
class Transaction:
    t=ATM()
    balance=0
    statement=[]

    def deposit(self,damount):
        # Storing the transaction in the statement
        self.statement.append(f"Deposited : {damount}")
        print('Pls Wait... Processing your transaction')
        time.sleep(2)
        self.balance+=damount
        print(f"Amount deposited successfully... Your current balance is : {self.balance}")

    def withdraw(self,wamount):
        print("Pls Wait... Processing your transaction")
        time.sleep(2)
        if wamount>self.balance:
            print("Insufficient balance... Try again")
        else:
            self.balance-=wamount
            self.statement.append(f"Withdrawn : {wamount}")
            print(f"Amount withdrawn successfully... Your current balance is : {self.balance}")

    def miniStatement(self):
        print("Transaction Statement:")
        print("----------------------")
        time.sleep(2)
        for transaction in self.statement:
            print(transaction)

    def ChangePin(self,old,new):
        print("Pls Wait... Processing your Pin change request...")
        time.sleep(2)
        if old==self.t.password:
            self.t.password=new
            print("Pin changed successfully")
        else:
            print("Old Pin is incorrect... Try again")

    def logout(self):
        print("Logging out...")
        time.sleep(2)
        print("Logged out successfully")
        exit()

print("Welcome to the ATM Management System")
a=int(input("Enter your account number : "))
b=int(input("Enter your password : "))

# Creating an object of the ATM class

atm=ATM()
atm.Validate(a,b)
t=Transaction()

while True:
    print("\nChoose an option : ")
    print("\n1. Deposit\n2. Withdraw\n3. Mini Statement\n4. Change Pin\n5. Logout")
    choice=int(input("Enter your choice : "))

    if choice==1:
        damount=int(input("Enter the amount to deposit :"))
        if damount %100==0 and damount>0:
            t.deposit(damount)
        else:
            print("Invalid amount ... pls enter valid amount. & Try again")

    elif choice==2:
        print(f"Your current balance is : {t.balance}")
        wamount=int(input("Enter the Withdrawal amount : "))
        if wamount % 100==0 and wamount>0:
            t.withdraw(wamount)
        else:
            print("Invalid amount ... pls enter valid amount. & Try again")
    
    elif choice==3:
        t.miniStatement()
    
    elif choice==4:
        old=int(input("Enter Your Old Pin : "))
        new=int(input("Enter Your New Pin : "))
        cPin=int(input("Enter Your New Pin Again : "))
        if new==cPin:
            t.ChangePin(old,new)
        else:
            print("New Pin does not match... Try again")
    
    elif choice==5:
        print("pls Wait... Processing your logout request...")
        time.sleep(2)
        print("Thank you for using the ATM Management System... Have a nice day!")
        exit()