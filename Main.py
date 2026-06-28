from bankingsystem import BankingSystem
bs=BankingSystem()

while True:


    print("\n======BANKING SYSTEM======")
    print("1.Create Account")
    print("2.Display All Accounts")
    print("3.Search Account")
    print("4.Deposit Money ")
    print("5.Withdraw Money")
    print("6.Delete Account ")
    print("7.Exit")

    choice=input("Enter Your Choice: ")

    if choice=="1":
        bs.create_account()

    elif choice=="2":
        bs.display_account()

    elif choice=="3":
        bs.search_account()

    elif choice=="4":
       bs.deposit_money()

    elif choice=="5":
       bs.withdraw_money()

    elif choice=="6":
       bs.delete_account()

    elif choice=="7":
        print("Exit")
        break

    else:
        print("Invalid choice.")