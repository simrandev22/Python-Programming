#Atm machine 
balance=50000.0
pin_code=1234

print("===welcome to ATM machine===")
print("******001")
print("loading ......")

user_pin=int(input("Please Engter your 4-digit Pin : "))

if user_pin==pin_code:
    while True:
        print("""
              =========ATM MENU=========
              1. Check balance
              2. Withdraw Funds
              3. Deposite Funds
              4. Exit  
              """)
        choice=input("Enter your choice (1-4) : ")
        if choice == '1':
            print(f"Your currect balance is . {balance:.2f}\n")
            
        elif choice == '2':
            withdraw_amt=float(input("Enter is your withdraw amount : Rs. "))
            balance-=withdraw_amt
            print(f"{withdraw_amt} withdraw successfully . Remaining balance is {balance}")
            break
            
        elif choice == '3':
            deposite_amt=float(input("Enter yoour deposite amount : Rs. "))
            balance+=deposite_amt
            print(f"{deposite_amt} deposited successfully!!. New Balance Rs,{balance} ")
            break
            
        elif choice=='4':
            print("Thanks for using out ATM!!!")
            break
        else:
            print("Enter a valid choice")
            
        

else:
    print("incorrect Pin, please try again later ...")