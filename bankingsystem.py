from bank import BankAccount

class BankingSystem():
    def __init__(self):
        self.accounts=[]
        
    def create_account(self):
        account_number = int(input("Enter Account Number: "))
        holder_name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: ₹"))
 
        account = BankAccount(account_number,holder_name,balance)
        self.accounts.append(account)
        print("Account created successfully!")

    def display_account(self):
        pass

    def search_account(self):
        account_number=int(input("Enter Account Number To Search:"))

    def deposit_money(self):
        pass

    def withdraw_money(self):
        pass

    def delete_account(self):
        account_number = int(input("Enter Account Number to delete: "))
 