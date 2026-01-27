# main.py - Main Program
from account import BankAccount
import json
import os

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Print a nice header"""
    clear_screen()
    print("=" * 50)
    print(f"🏦 {title}")
    print("=" * 50)

def create_account():
    """Create a new bank account"""
    print_header("CREATE NEW ACCOUNT")
    
    name = input("Enter your full name: ")
    
    # Get initial balance with error handling
    while True:
        try:
            initial = float(input("Initial deposit amount: $"))
            if initial < 0:
                print("❌ Cannot deposit negative amount!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid number!")
    
    # Create account
    account = BankAccount(name, initial)
    print(f"\n✅ Account created successfully!")
    print(f"   Account Number: {account.account_number}")
    print(f"   Account Holder: {account.name}")
    print(f"   Initial Balance: ${account.balance:.2f}")
    
    return account

def account_menu(account):
    """Menu for a specific account"""
    while True:
        print_header(f"ACCOUNT: {account.name}")
        print(f"Balance: ${account.balance:.2f}")
        print(f"Account #: {account.account_number}")
        print("-" * 40)
        
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. View Statement")
        print("4. Back to Main Menu")
        
        choice = input("\nChoose option (1-4): ")
        
        if choice == "1":
            try:
                amount = float(input("Deposit amount: $"))
                account.deposit(amount)
            except:
                print("❌ Invalid amount!")
        
        elif choice == "2":
            try:
                amount = float(input("Withdraw amount: $"))
                account.withdraw(amount)
            except:
                print("❌ Invalid amount!")
        
        elif choice == "3":
            print("\n📜 RECENT TRANSACTIONS:")
            transactions = account.get_statement(10)
            if not transactions:
                print("No transactions yet")
            else:
                for t in transactions:
                    print(f"{t['date']}: {t['description']} - ${t['amount']:.2f}")
        
        elif choice == "4":
            break
        
        else:
            print("❌ Invalid choice!")
        
        input("\nPress Enter to continue...")

def save_accounts(accounts, filename="data/accounts.json"):
    """Save accounts to JSON file"""
    try:
        # Create data directory if it doesn't exist
        os.makedirs("data", exist_ok=True)
        
        # Convert accounts to dictionaries
        data = {
            "bank_name": "Python Bank",
            "total_accounts": BankAccount.total_accounts,
            "accounts": [acc.to_dict() for acc in accounts]
        }
        
        # Save to file
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Saved {len(accounts)} accounts to {filename}")
        return True
    
    except Exception as e:
        print(f"❌ Error saving: {e}")
        return False

def load_accounts(filename="data/accounts.json"):
    """Load accounts from JSON file"""
    try:
        if not os.path.exists(filename):
            print(f"⚠️  No saved accounts found")
            return []
        
        with open(filename, "r") as f:
            data = json.load(f)
        
        accounts = []
        for acc_data in data.get("accounts", []):
            account = BankAccount(acc_data["name"], acc_data["balance"])
            account.account_number = acc_data["account_number"]
            account.transactions = acc_data.get("transactions", [])
            account.is_active = acc_data.get("is_active", True)
            accounts.append(account)
        
        print(f"✅ Loaded {len(accounts)} accounts")
        return accounts
    
    except Exception as e:
        print(f"❌ Error loading: {e}")
        return []

def main():
    """Main program"""
    # Load existing accounts
    accounts = load_accounts()
    
    while True:
        print_header("MAIN MENU")
        print(f"Total Accounts: {BankAccount.total_accounts}")
        print("-" * 40)
        
        print("1. Create New Account")
        print("2. Select Existing Account")
        print("3. View All Accounts")
        print("4. Save Accounts")
        print("5. Exit")
        
        choice = input("\nChoose option (1-5): ")
        
        if choice == "1":
            new_account = create_account()
            accounts.append(new_account)
            input("\nPress Enter to continue...")
        
        elif choice == "2":
            if not accounts:
                print("❌ No accounts exist. Create one first!")
            else:
                print("\nSelect Account:")
                for i, acc in enumerate(accounts, 1):
                    print(f"{i}. {acc}")
                
                try:
                    idx = int(input("\nAccount number: ")) - 1
                    if 0 <= idx < len(accounts):
                        account_menu(accounts[idx])
                    else:
                        print("❌ Invalid account number!")
                except:
                    print("❌ Please enter a valid number!")
            
            input("\nPress Enter to continue...")
        
        elif choice == "3":
            print_header("ALL ACCOUNTS")
            if not accounts:
                print("No accounts found")
            else:
                total_balance = sum(acc.balance for acc in accounts)
                for i, acc in enumerate(accounts, 1):
                    print(f"{i}. {acc}")
                print(f"\n📊 Total Bank Balance: ${total_balance:.2f}")
            
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            save_accounts(accounts)
            input("\nPress Enter to continue...")
        
        elif choice == "5":
            save = input("\nSave before exiting? (y/n): ").lower()
            if save.startswith("y"):
                save_accounts(accounts)
            print("👋 Thank you for banking with us!")
            break
        
        else:
            print("❌ Invalid choice!")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()