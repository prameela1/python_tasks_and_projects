balance =30000
def checkbalance():
    print(f"Your available balance is:{balance}")

def deposit():
    global balance
    amount= float(input("enter the amount to deposit: ")) 
    if  amount>0:
        balance+=amount
        print(f"{amount}is successfully deposited!")
        checkbalance()
    else:
        print("invalid amount")

def withdraw():
    global balance
    amount=float(input("enter the amount to withdraw: "))
    if amount>balance:
        print("insufficient Balance")  
    elif amount<=0:
        print("invalid amount")
    else:
        balance-=amount
        print(f"{amount }has been withdrawn successfully!") 
        checkbalance()
def atm_menu():
    while True:
        print("\n------ATM Menu------")  
        print("1.Check balance") 
        print("2.Deposit")  
        print("3.Withdraw")   
        print("4.Exit")  

        choice=input("enter your choice:")
        if choice=="1":
            checkbalance()
        elif choice=="2":
            deposit()
        elif choice=="3":
            withdraw()
        elif choice=="4":
            print("Thank you for using the ATM!") 
            break
        else:
            print("invalid choice")   
atm_menu()                     

             
