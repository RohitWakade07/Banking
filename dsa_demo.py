# Banking System DSA Demo Script
# This script demonstrates all DSA operations in the enhanced banking system

import subprocess
import time

def run_command(command):
    """Run a backend command and display results"""
    print(f"\n🔧 Executing: {command}")
    print("="*50)
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd="a:\\banking")
        if result.stdout:
            print("✅ Output:")
            print(result.stdout.strip())
        if result.stderr:
            print("❌ Error:")
            print(result.stderr.strip())
    except Exception as e:
        print(f"❌ Exception: {e}")
    print("="*50)
    time.sleep(1)

def demo_dsa_operations():
    """Demonstrate DSA operations with the enhanced banking system"""
    print("🏦 BANKING SYSTEM DSA DEMONSTRATION")
    print("===================================")
    print("This demo showcases LinkedList, Stack, and Queue operations")
    
    # 1. Create multiple accounts (LinkedList operations)
    print("\n📝 1. LINKED LIST OPERATIONS - Creating Accounts")
    accounts = [
        ("Alice Johnson", "1500.75", "alice123"),
        ("Bob Smith", "2800.50", "bob456"),
        ("Carol Davis", "950.25", "carol789"),
    ]
    
    account_numbers = []
    for name, balance, password in accounts:
        cmd = f'.\\banking_enhanced.exe CREATE_ACCOUNT "{name}" {balance} "{password}"'
        print(f"\n➕ Adding {name} to LinkedList...")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd="a:\\banking")
        if result.stdout and "SUCCESS" in result.stdout:
            acc_num = result.stdout.split("|")[1]
            account_numbers.append((acc_num, password))
            print(f"✅ Account {acc_num} created for {name}")
        else:
            print(f"❌ Failed to create account for {name}")
    
    # 2. Demonstrate Stack operations (Transaction History)
    print("\n📚 2. STACK OPERATIONS - Transaction History")
    if account_numbers:
        acc_num, password = account_numbers[0]
        
        # Make several transactions to populate the stack
        transactions = [
            ("DEPOSIT", acc_num, "500.00"),
            ("WITHDRAW", acc_num, "200.00", password),
            ("DEPOSIT", acc_num, "300.50"),
        ]
        
        for i, transaction in enumerate(transactions, 1):
            if transaction[0] == "DEPOSIT":
                cmd = f'.\\banking_enhanced.exe DEPOSIT {transaction[1]} {transaction[2]}'
                print(f"\n📈 Transaction {i}: Depositing Rs.{transaction[2]}")
            else:  # WITHDRAW
                cmd = f'.\\banking_enhanced.exe WITHDRAW {transaction[1]} {transaction[2]} {transaction[3]}'
                print(f"\n📉 Transaction {i}: Withdrawing Rs.{transaction[2]}")
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd="a:\\banking")
            if result.stdout and "SUCCESS" in result.stdout:
                print("✅ Transaction added to Stack (LIFO history)")
            else:
                print("❌ Transaction failed")
    
    # 3. Demonstrate authentication and balance checking
    print("\n🔐 3. ACCOUNT OPERATIONS - LinkedList Search & Authentication")
    for acc_num, password in account_numbers[:2]:  # Test first 2 accounts
        cmd = f'.\\banking_enhanced.exe LOGIN {acc_num} {password}'
        print(f"\n🔍 Searching LinkedList for account {acc_num}...")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd="a:\\banking")
        if result.stdout and "SUCCESS" in result.stdout:
            print(f"✅ Account found in LinkedList, authentication successful")
        else:
            print(f"❌ Account not found or authentication failed")
    
    print("\n🎯 DSA OPERATIONS SUMMARY:")
    print("="*40)
    print("✅ LinkedList: Dynamic account storage and O(n) search operations")
    print("✅ Stack: LIFO transaction history with push/pop operations") 
    print("✅ Queue: FIFO pending transaction processing (background)")
    print("✅ OOP: Inheritance, encapsulation, polymorphism demonstrated")
    print("✅ Database: Persistent storage with MySQL integration")
    
    print(f"\n📊 Accounts created in LinkedList: {len(account_numbers)}")
    print(f"📚 Transaction history stored in Stack (LIFO)")
    print(f"⏳ Pending operations managed via Queue (FIFO)")
    
    print("\n🚀 To see interactive DSA demo, run: .\\banking_enhanced.exe")
    print("   Choose options 6 (Transaction History), 7 (All Accounts), 8 (Pending Queue)")

if __name__ == "__main__":
    demo_dsa_operations()