import random
from datetime import datetime

class Account:
    def __init__(self, account_number, name, phone, gender, age_or_dob):
        self.account_number = account_number
        self.name = name
        self.phone = phone
        self.gender = gender
        self.age_or_dob = age_or_dob
        self.balance = 0.0
        self.transactions = []  # List to store transaction history records

    def add_transaction(self, t_type, amount):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.transactions.append({
            'timestamp': timestamp,
            'type': t_type,
            'amount': amount,
            'balance_after': self.balance
        })

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.add_transaction('Deposit', amount)
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.add_transaction('Withdrawal', amount)
            return True
        return False

    def display_details(self):
        print('\n' + '='*30)
        print('       ACCOUNT DETAILS')
        print('='*30)
        print(f'Account Number : {self.account_number}')
        print(f'Holder Name    : {self.name}')
        print(f'Phone Number   : {self.phone}')
        print(f'Gender         : {self.gender}')
        print(f'Age / DOB      : {self.age_or_dob}')
        print(f'Current Balance: ${self.balance:.2f}')
        print('='*30)

    def display_last_transactions(self, count=5):
        print('\n' + '='*45)
        print(f'     LAST {count} TRANSACTIONS FOR ACCOUNT {self.account_number}')
        print('='*45)
        if not self.transactions:
            print('No transactions recorded yet.')
        else:
            # Fetch the last 'count' transactions in reverse chronological order
            for t in self.transactions[-count:][::-1]:
                print(f"[{t['timestamp']}] {t['type']}: ${t['amount']:.2f} | Balance: ${t['balance_after']:.2f}")
        print('='*45)

class BankSystem:
    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    def create_account(self):
        print('\n--- Create New Account ---')
        name = input('Enter Name: ').strip()
        phone = input('Enter Phone Number: ').strip()
        gender = input('Enter Gender: ').strip()
        age_or_dob = input('Enter Age or Date of Birth: ').strip()

        # Preview details
        print('\n--- Preview Account Details ---')
        print(f'Name: {name}')
        print(f'Phone: {phone}')
        print(f'Gender: {gender}')
        print(f'Age/DOB: {age_or_dob}')
        print('Initial Balance: $0.00')

        confirm = input('Confirm creating this account? (yes/no): ').strip().lower()
        if confirm in ['yes', 'y']:
            acc_num = self.next_account_number
            self.next_account_number += 1
            new_account = Account(acc_num, name, phone, gender, age_or_dob)
            self.accounts[acc_num] = new_account
            print(f'\nSuccess! Account created. Account Number: {acc_num}')
        else:
            print('\nAccount creation cancelled.')

    def check_details(self):
        print('\n--- Check Account Details ---')
        try:
            acc_num = int(input('Enter Account Number: '))
            if acc_num in self.accounts:
                self.accounts[acc_num].display_details()
            else:
                print('Account number not found.')
        except ValueError:
            print('Invalid input.')

    def deposit_money(self):
        print('\n--- Deposit Money ---')
        try:
            acc_num = int(input('Enter Account Number: '))
            if acc_num in self.accounts:
                account = self.accounts[acc_num]
                confirm_name = input(f'Confirm identity. Is the name on this account "{account.name}"? (yes/no): ').strip().lower()
                if confirm_name in ['yes', 'y']:
                    amount = float(input('Enter Deposit Amount: '))
                    if account.deposit(amount):
                        print(f'Successfully deposited ${amount:.2f}. New Balance: ${account.balance:.2f}')
                    else:
                        print('Invalid deposit amount.')
                else:
                    print('Deposit cancelled. Name verification failed.')
            else:
                print('Account not found.')
        except ValueError:
            print('Invalid input.')

    def withdraw_money(self):
        print('\n--- Withdraw Money ---')
        try:
            acc_num = int(input('Enter Account Number: '))
            if acc_num in self.accounts:
                account = self.accounts[acc_num]
                confirm_name = input(f'Confirm identity. Is the name on this account "{account.name}"? (yes/no): ').strip().lower()
                if confirm_name in ['yes', 'y']:
                    amount = float(input('Enter Withdrawal Amount: '))
                    if account.withdraw(amount):
                        print(f'Successfully withdrew ${amount:.2f}. New Balance: ${account.balance:.2f}')
                    else:
                        print('Withdrawal failed. Insufficient balance or invalid amount.')
                else:
                    print('Withdrawal cancelled. Name verification failed.')
            else:
                print('Account not found.')
        except ValueError:
            print('Invalid input.')

    def check_balance(self):
        print('\n--- Check Balance ---')
        try:
            acc_num = int(input('Enter Account Number: '))
            if acc_num in self.accounts:
                account = self.accounts[acc_num]
                print(f'Account Balance: ${account.balance:.2f}')
            else:
                print('Account not found.')
        except ValueError:
            print('Invalid input.')

    def view_transactions(self):
        print('\n--- View Transaction History ---')
        try:
            acc_num = int(input('Enter Account Number: '))
            if acc_num in self.accounts:
                self.accounts[acc_num].display_last_transactions(5)
            else:
                print('Account not found.')
        except ValueError:
            print('Invalid input.')

def main():
    bank = BankSystem()
    while True:
        print('\n' + '*'*40)
        print('         BANKING SYSTEM MENU')
        print('*'*40)
        print('1. Create Account')
        print('2. Check Account Details')
        print('3. Deposit Money')
        print('4. Withdraw Money')
        print('5. Check Balance')
        print('6. See Last 5 Transactions')
        print('7. Exit')
        print('*'*40)

        choice = input('Enter your choice (1-7): ').strip()
        if choice == '1':
            bank.create_account()
        elif choice == '2':
            bank.check_details()
        elif choice == '3':
            bank.deposit_money()
        elif choice == '4':
            bank.withdraw_money()
        elif choice == '5':
            bank.check_balance()
        elif choice == '6':
            bank.view_transactions()
        elif choice == '7':
            print('\nExiting System. Goodbye!')
            break
        else:
            print('\nInvalid choice. Please choose 1-7.')

if __name__ == "__main__":
    main()
