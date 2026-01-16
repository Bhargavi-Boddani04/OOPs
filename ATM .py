#ATM Project
print("***************************ATM Project using CLASS************************")
class ATM:
    def __init (self):
      self.balance=0

    #Credit money
    def credit(self,amount):
        if amount<=0:
            print("Please enter a positive amount.")

        self.balance+=amount
print(f" Rs.500 credited to your account.")

#Debit money
def debit(self,amount):
    if amount<=0:
        print("Please enter a positive amount.")

    elif amount>self.balance:
        print("Insufficient balance.")
    else:
        self.balance-=amount
        print(f"Rs 200 debited from your account.")

    
    #Show balance
    def show_balance(self):
        print(f"Your current balance is: Rs {self.balance}")


#--------------Main Program------------------
atm=ATM()  #Create ATM object

while True:
    print("\n ATM Menu.")
    print("1.Credit")
    print("2.Debit")
    print("3.Balance")
    print("4.Exit")


    choice=input("Enter your choice (1-4):")

    if choice == '1':
        amount=float(input("Enter amount to credit"))
        atm.credit(amount)

    elif choice =='2':
        amount= float(input("Enter amount to debit"))
        atm.debit(amount)

    elif choice == '3':
        atm.show_balance()

    elif choice == '4':
        print("Thank you for using the ATM.Good bye!")
        break

    else:
        print("Invalid choice.Please try again.")

