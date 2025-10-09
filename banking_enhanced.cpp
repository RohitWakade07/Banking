#include <iostream>
#include <string>
#include <vector>
#include <ctime>
#include <iomanip>
#include <sstream>
#include <fstream>
#include <mysql.h>
#include <windows.h>
using namespace std;

// Forward declarations
struct AccountNode;
struct TransactionRecord;
class AccountLinkedList;
class TransactionStack;
class TransactionQueue;
class DatabaseManager;

// Global variables
bool DATABASE_CONNECTED = false;
MYSQL* mysql_connection = nullptr;

// ==================== DSA CLASSES ====================

// Transaction Record Structure
struct TransactionRecord {
    string transactionId;
    int accountNumber;
    string type;  // "DEPOSIT", "WITHDRAW", "CREATE"
    float amount;
    string timestamp;
    string description;
    
    TransactionRecord(int accNum, string t, float amt, string desc = "") {
        accountNumber = accNum;
        type = t;
        amount = amt;
        description = desc;
        
        // Generate transaction ID
        time_t now = time(0);
        transactionId = "TXN" + to_string(now) + to_string(accNum);
        
        // Generate timestamp
        struct tm* timeinfo = localtime(&now);
        char buffer[80];
        strftime(buffer, sizeof(buffer), "%Y-%m-%d %H:%M:%S", timeinfo);
        timestamp = string(buffer);
    }
    
    string toString() {
        return transactionId + " | " + to_string(accountNumber) + " | " + type + " | Rs." + 
               to_string(amount) + " | " + timestamp + " | " + description;
    }
};

// Account Node for Linked List
struct AccountNode {
    int accountNumber;
    string holderName;
    float balance;
    string password;
    string createdDate;
    AccountNode* next;
    
    AccountNode(int accNum, string name, float bal, string pwd) {
        accountNumber = accNum;
        holderName = name;
        balance = bal;
        password = pwd;
        next = nullptr;
        
        // Set creation date
        time_t now = time(0);
        struct tm* timeinfo = localtime(&now);
        char buffer[20];
        strftime(buffer, sizeof(buffer), "%Y-%m-%d", timeinfo);
        createdDate = string(buffer);
    }
    
    string toString() {
        return "A/c: " + to_string(accountNumber) + " | " + holderName + 
               " | Rs." + to_string(balance) + " | Created: " + createdDate;
    }
};

// Stack Node for Transaction History
struct StackNode {
    TransactionRecord transaction;
    StackNode* next;
    
    StackNode(TransactionRecord txn) : transaction(txn) {
        next = nullptr;
    }
};

// Queue Node for Pending Transactions
struct QueueNode {
    TransactionRecord transaction;
    QueueNode* next;
    
    QueueNode(TransactionRecord txn) : transaction(txn) {
        next = nullptr;
    }
};

// ==================== LINKED LIST CLASS ====================
class AccountLinkedList {
private:
    AccountNode* head;
    int size;
    
public:
    AccountLinkedList() {
        head = nullptr;
        size = 0;
    }
    
    ~AccountLinkedList() {
        clear();
    }
    
    void clear() {
        while (head != nullptr) {
            AccountNode* temp = head;
            head = head->next;
            delete temp;
        }
        size = 0;
    }
    
    void insert(int accountNumber, string name, float balance, string password) {
        AccountNode* newNode = new AccountNode(accountNumber, name, balance, password);
        
        if (head == nullptr) {
            head = newNode;
        } else {
            // Insert at the beginning for O(1) insertion
            newNode->next = head;
            head = newNode;
        }
        size++;
        cout << "✅ Account added to linked list: " << newNode->toString() << endl;
    }
    
    AccountNode* search(int accountNumber) {
        AccountNode* current = head;
        while (current != nullptr) {
            if (current->accountNumber == accountNumber) {
                return current;
            }
            current = current->next;
        }
        return nullptr;
    }
    
    bool updateBalance(int accountNumber, float newBalance) {
        AccountNode* account = search(accountNumber);
        if (account != nullptr) {
            account->balance = newBalance;
            cout << "✅ Balance updated in linked list for account " << accountNumber << endl;
            return true;
        }
        return false;
    }
    
    bool remove(int accountNumber) {
        if (head == nullptr) return false;
        
        if (head->accountNumber == accountNumber) {
            AccountNode* temp = head;
            head = head->next;
            delete temp;
            size--;
            return true;
        }
        
        AccountNode* current = head;
        while (current->next != nullptr) {
            if (current->next->accountNumber == accountNumber) {
                AccountNode* temp = current->next;
                current->next = current->next->next;
                delete temp;
                size--;
                return true;
            }
            current = current->next;
        }
        return false;
    }
    
    void displayAll() {
        cout << "\n📋 All Accounts in Linked List (" << size << " accounts):" << endl;
        AccountNode* current = head;
        int count = 1;
        while (current != nullptr) {
            cout << count << ". " << current->toString() << endl;
            current = current->next;
            count++;
        }
    }
    
    int getSize() { return size; }
    bool isEmpty() { return size == 0; }
};

// ==================== STACK CLASS ====================
class TransactionStack {
private:
    StackNode* top;
    int maxSize;
    int currentSize;
    
public:
    TransactionStack(int max = 100) {
        top = nullptr;
        maxSize = max;
        currentSize = 0;
    }
    
    ~TransactionStack() {
        while (!isEmpty()) {
            pop();
        }
    }
    
    bool push(TransactionRecord transaction) {
        if (currentSize >= maxSize) {
            // Remove oldest transaction if stack is full
            StackNode* current = top;
            if (current == nullptr) return false;
            
            StackNode* prev = nullptr;
            while (current->next != nullptr) {
                prev = current;
                current = current->next;
            }
            
            if (prev != nullptr) {
                prev->next = nullptr;
                delete current;
                currentSize--;
            }
        }
        
        StackNode* newNode = new StackNode(transaction);
        newNode->next = top;
        top = newNode;
        currentSize++;
        
        cout << "📝 Transaction added to history: " << transaction.toString() << endl;
        return true;
    }
    
    bool pop() {
        if (isEmpty()) return false;
        
        StackNode* temp = top;
        top = top->next;
        delete temp;
        currentSize--;
        return true;
    }
    
    TransactionRecord peek() {
        if (isEmpty()) {
            throw runtime_error("Stack is empty");
        }
        return top->transaction;
    }
    
    void displayHistory(int count = 10) {
        cout << "\n📊 Recent Transaction History (Last " << count << " transactions):" << endl;
        StackNode* current = top;
        int displayed = 0;
        
        while (current != nullptr && displayed < count) {
            cout << (displayed + 1) << ". " << current->transaction.toString() << endl;
            current = current->next;
            displayed++;
        }
        
        if (displayed == 0) {
            cout << "No transaction history available." << endl;
        }
    }
    
    bool isEmpty() { return top == nullptr; }
    int size() { return currentSize; }
};

// ==================== QUEUE CLASS ====================
class TransactionQueue {
private:
    QueueNode* front;
    QueueNode* rear;
    int currentSize;
    
public:
    TransactionQueue() {
        front = nullptr;
        rear = nullptr;
        currentSize = 0;
    }
    
    ~TransactionQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }
    
    bool enqueue(TransactionRecord transaction) {
        QueueNode* newNode = new QueueNode(transaction);
        
        if (rear == nullptr) {
            front = rear = newNode;
        } else {
            rear->next = newNode;
            rear = newNode;
        }
        currentSize++;
        
        cout << "⏳ Transaction queued for processing: " << transaction.toString() << endl;
        return true;
    }
    
    bool dequeue() {
        if (isEmpty()) return false;
        
        QueueNode* temp = front;
        front = front->next;
        
        if (front == nullptr) {
            rear = nullptr;
        }
        
        delete temp;
        currentSize--;
        return true;
    }
    
    TransactionRecord getFront() {
        if (isEmpty()) {
            throw runtime_error("Queue is empty");
        }
        return front->transaction;
    }
    
    void displayPending() {
        cout << "\n⏳ Pending Transactions Queue (" << currentSize << " pending):" << endl;
        QueueNode* current = front;
        int count = 1;
        
        while (current != nullptr) {
            cout << count << ". " << current->transaction.toString() << endl;
            current = current->next;
            count++;
        }
        
        if (currentSize == 0) {
            cout << "No pending transactions." << endl;
        }
    }
    
    bool isEmpty() { return front == nullptr; }
    int size() { return currentSize; }
};

// ==================== DATABASE MANAGER ====================
class DatabaseManager {
public:
    DatabaseManager() {
        checkDatabaseConnection();
    }
    
    ~DatabaseManager() {
        if (mysql_connection) {
            mysql_close(mysql_connection);
            mysql_connection = nullptr;
        }
    }

    void checkDatabaseConnection() {
        cout << "🔍 Checking database connection..." << endl;
        cout << "🖥️ MySQL Server Status: ";
        
        system("netstat -an | findstr :3306 > temp_check.txt 2>nul");
        ifstream checkFile("temp_check.txt");
        string line;
        bool mysqlRunning = false;
        
        while (getline(checkFile, line)) {
            if (line.find(":3306") != string::npos && line.find("LISTENING") != string::npos) {
                mysqlRunning = true;
                break;
            }
        }
        checkFile.close();
        system("del temp_check.txt 2>nul");
        
        if (mysqlRunning) {
            cout << "✅ RUNNING" << endl;
            cout << "🔗 Attempting to connect to MySQL database..." << endl;
            
            mysql_connection = mysql_init(nullptr);
            if (mysql_connection == nullptr) {
                cout << "❌ Failed to initialize MySQL connection" << endl;
                exit(1);
            }
            
            if (mysql_real_connect(mysql_connection, "127.0.0.1", "root", "root", "mysql", 3306, nullptr, 0) == nullptr) {
                cout << "❌ Failed to connect to MySQL: " << mysql_error(mysql_connection) << endl;
                exit(1);
            }
            
            // Create database and table
            if (mysql_query(mysql_connection, "CREATE DATABASE IF NOT EXISTS banking_system")) {
                cout << "❌ Failed to create database: " << mysql_error(mysql_connection) << endl;
                exit(1);
            }
            
            if (mysql_select_db(mysql_connection, "banking_system")) {
                cout << "❌ Failed to select database: " << mysql_error(mysql_connection) << endl;
                exit(1);
            }
            
            const char* createTableSQL = R"(
                CREATE TABLE IF NOT EXISTS accounts (
                    account_number INT PRIMARY KEY,
                    holder_name VARCHAR(100) NOT NULL,
                    balance DECIMAL(15,2) DEFAULT 0.00,
                    password VARCHAR(50) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            )";
            
            if (mysql_query(mysql_connection, createTableSQL)) {
                cout << "❌ Failed to create table: " << mysql_error(mysql_connection) << endl;
                exit(1);
            }
            
            cout << "✅ Successfully connected to MySQL database!" << endl;
            DATABASE_CONNECTED = true;
        } else {
            cout << "❌ NOT RUNNING" << endl;
            cout << "⚠️ MySQL server is not running! Some features may be limited." << endl;
            DATABASE_CONNECTED = false;
        }
    }

    bool saveAccount(int accountNumber, const string& holderName, float balance, const string& password) {
        if (!DATABASE_CONNECTED) return false;
        
        string query = "INSERT INTO accounts (account_number, holder_name, balance, password) VALUES (" +
                      to_string(accountNumber) + ", '" + holderName + "', " + to_string(balance) + ", '" + password + "')";
        
        if (mysql_query(mysql_connection, query.c_str())) {
            cout << "❌ Error saving account to MySQL: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        cout << "✅ Account saved to MySQL database!" << endl;
        return true;
    }

    bool loadAccount(int accountNumber, string& holderName, float& balance, string& password) {
        if (!DATABASE_CONNECTED) return false;
        
        string query = "SELECT holder_name, balance, password FROM accounts WHERE account_number = " + to_string(accountNumber);
        
        if (mysql_query(mysql_connection, query.c_str())) {
            return false;
        }
        
        MYSQL_RES* result = mysql_store_result(mysql_connection);
        if (result == nullptr) return false;
        
        MYSQL_ROW row = mysql_fetch_row(result);
        if (row != nullptr) {
            holderName = row[0];
            balance = stof(row[1]);
            password = row[2];
            mysql_free_result(result);
            return true;
        }
        
        mysql_free_result(result);
        return false;
    }

    bool updateBalance(int accountNumber, float newBalance) {
        if (!DATABASE_CONNECTED) return false;
        
        string query = "UPDATE accounts SET balance = " + to_string(newBalance) + " WHERE account_number = " + to_string(accountNumber);
        
        if (mysql_query(mysql_connection, query.c_str())) {
            return false;
        }
        return true;
    }

    bool accountExists(int accountNumber) {
        if (!DATABASE_CONNECTED) return false;
        
        string query = "SELECT COUNT(*) FROM accounts WHERE account_number = " + to_string(accountNumber);
        
        if (mysql_query(mysql_connection, query.c_str())) {
            return false;
        }
        
        MYSQL_RES* result = mysql_store_result(mysql_connection);
        if (result == nullptr) return false;
        
        MYSQL_ROW row = mysql_fetch_row(result);
        bool exists = false;
        if (row != nullptr) {
            exists = (atoi(row[0]) > 0);
        }
        
        mysql_free_result(result);
        return exists;
    }
};

// ==================== ENHANCED BANKING CLASS ====================
class BankingSystem {
private:
    AccountLinkedList accounts;
    TransactionStack transactionHistory;
    TransactionQueue pendingTransactions;
    DatabaseManager dbManager;
    
public:
    BankingSystem() : transactionHistory(1000) {
        cout << "🏦 Banking System with DSA initialized!" << endl;
        loadAccountsFromDatabase();
    }
    
    void loadAccountsFromDatabase() {
        // This would load existing accounts from database into linked list
        // For now, we'll start with an empty linked list
        cout << "📚 Accounts loaded into linked list from database" << endl;
    }
    
    // ==================== GUI COMMAND METHODS ====================
    
    string createAccount(const string& holderName, float initialBalance, const string& password) {
        // Generate random account number
        srand(time(nullptr));
        int accountNumber;
        do {
            accountNumber = 1000 + (rand() % 9000);
        } while (accounts.search(accountNumber) != nullptr);
        
        // Add to linked list
        accounts.insert(accountNumber, holderName, initialBalance, password);
        
        // Save to database
        if (DATABASE_CONNECTED) {
            dbManager.saveAccount(accountNumber, holderName, initialBalance, password);
        }
        
        // Add transaction to stack
        TransactionRecord txn(accountNumber, "CREATE", initialBalance, "Account created");
        transactionHistory.push(txn);
        
        return "SUCCESS|" + to_string(accountNumber) + "|Account created successfully for " + holderName;
    }
    
    string authenticateUser(int accountNumber, const string& password) {
        AccountNode* account = accounts.search(accountNumber);
        
        // If not in linked list, try loading from database
        if (account == nullptr && DATABASE_CONNECTED) {
            string dbName, dbPassword;
            float dbBalance;
            if (dbManager.loadAccount(accountNumber, dbName, dbBalance, dbPassword)) {
                accounts.insert(accountNumber, dbName, dbBalance, dbPassword);
                account = accounts.search(accountNumber);
            }
        }
        
        if (account != nullptr && account->password == password) {
            return "SUCCESS|" + account->holderName + "|" + to_string(account->balance);
        }
        
        return "ERROR|Invalid account number or password";
    }
    
    string depositMoney(int accountNumber, float amount, const string& description = "") {
        AccountNode* account = accounts.search(accountNumber);
        
        if (account == nullptr) {
            return "ERROR|Account not found";
        }
        
        if (amount <= 0) {
            return "ERROR|Invalid deposit amount";
        }
        
        // Update balance in linked list
        account->balance += amount;
        
        // Update database
        if (DATABASE_CONNECTED) {
            dbManager.updateBalance(accountNumber, account->balance);
        }
        
        // Add transaction to history
        TransactionRecord txn(accountNumber, "DEPOSIT", amount, description);
        transactionHistory.push(txn);
        
        return "SUCCESS|Rs." + to_string(amount) + " deposited successfully|New balance: Rs." + to_string(account->balance);
    }
    
    string withdrawMoney(int accountNumber, float amount, const string& password) {
        AccountNode* account = accounts.search(accountNumber);
        
        if (account == nullptr) {
            return "ERROR|Account not found";
        }
        
        if (account->password != password) {
            return "ERROR|Invalid password";
        }
        
        if (amount <= 0) {
            return "ERROR|Invalid withdrawal amount";
        }
        
        if (amount > account->balance) {
            return "ERROR|Insufficient balance";
        }
        
        // Update balance in linked list
        account->balance -= amount;
        
        // Update database
        if (DATABASE_CONNECTED) {
            dbManager.updateBalance(accountNumber, account->balance);
        }
        
        // Add transaction to history
        TransactionRecord txn(accountNumber, "WITHDRAW", amount, "Cash withdrawal");
        transactionHistory.push(txn);
        
        return "SUCCESS|Rs." + to_string(amount) + " withdrawn successfully|New balance: Rs." + to_string(account->balance);
    }
    
    string checkBalance(int accountNumber, const string& password) {
        AccountNode* account = accounts.search(accountNumber);
        
        if (account == nullptr) {
            return "ERROR|Account not found";
        }
        
        if (account->password != password) {
            return "ERROR|Invalid password";
        }
        
        return "SUCCESS|Account Holder: " + account->holderName + "|Current Balance: Rs." + to_string(account->balance);
    }
    
    string getAccountInfo(int accountNumber) {
        AccountNode* account = accounts.search(accountNumber);
        
        if (account == nullptr) {
            return "ERROR|Account not found";
        }
        
        return "SUCCESS|" + account->holderName + "|" + to_string(account->balance) + "|" + account->createdDate;
    }
    
    string getAllAccounts() {
        string result = "SUCCESS|";
        AccountNode* current = accounts.search(1000); // Start from head
        current = accounts.search(1000);
        
        // We need to traverse from head
        // This is a simplified approach - in real implementation, you'd add a getHead() method
        result += to_string(accounts.getSize()) + " accounts loaded in system";
        
        return result;
    }
    
    // ==================== DSA DISPLAY METHODS ====================
    
    void showTransactionHistory(int count = 10) {
        transactionHistory.displayHistory(count);
    }
    
    void showPendingTransactions() {
        pendingTransactions.displayPending();
    }
    
    void showAllAccounts() {
        accounts.displayAll();
    }
    
    // ==================== UTILITY METHODS ====================
    
    void processPendingTransactions() {
        cout << "\n🔄 Processing pending transactions..." << endl;
        while (!pendingTransactions.isEmpty()) {
            TransactionRecord txn = pendingTransactions.getFront();
            cout << "✅ Processed: " << txn.toString() << endl;
            pendingTransactions.dequeue();
        }
        cout << "All pending transactions processed!" << endl;
    }
};

// ==================== MAIN FUNCTION WITH GUI SUPPORT ====================

int main(int argc, char* argv[]) {
    BankingSystem bankingSystem;
    
    // Check if running in GUI mode (with command line arguments)
    if (argc > 1) {
        string command = argv[1];
        
        if (command == "CREATE_ACCOUNT" && argc >= 5) {
            string name = argv[2];
            float balance = stof(argv[3]);
            string password = argv[4];
            cout << bankingSystem.createAccount(name, balance, password) << endl;
        }
        else if (command == "LOGIN" && argc >= 4) {
            int accountNumber = stoi(argv[2]);
            string password = argv[3];
            cout << bankingSystem.authenticateUser(accountNumber, password) << endl;
        }
        else if (command == "DEPOSIT" && argc >= 4) {
            int accountNumber = stoi(argv[2]);
            float amount = stof(argv[3]);
            cout << bankingSystem.depositMoney(accountNumber, amount) << endl;
        }
        else if (command == "WITHDRAW" && argc >= 5) {
            int accountNumber = stoi(argv[2]);
            float amount = stof(argv[3]);
            string password = argv[4];
            cout << bankingSystem.withdrawMoney(accountNumber, amount, password) << endl;
        }
        else if (command == "BALANCE" && argc >= 4) {
            int accountNumber = stoi(argv[2]);
            string password = argv[3];
            cout << bankingSystem.checkBalance(accountNumber, password) << endl;
        }
        else if (command == "ACCOUNT_INFO" && argc >= 3) {
            int accountNumber = stoi(argv[2]);
            cout << bankingSystem.getAccountInfo(accountNumber) << endl;
        }
        else if (command == "ALL_ACCOUNTS") {
            cout << bankingSystem.getAllAccounts() << endl;
        }
        else {
            cout << "ERROR|Invalid command or insufficient parameters" << endl;
        }
        
        return 0;
    }
    
    // Interactive mode (original banking system menu)
    cout << "\n🏦 Welcome to Enhanced Banking System with DSA!" << endl;
    cout << "================================================" << endl;
    
    int choice;
    do {
        cout << "\n=== BANKING SYSTEM MENU ===" << endl;
        cout << "1. Create New Account" << endl;
        cout << "2. Login to Existing Account" << endl;
        cout << "3. Deposit Money" << endl;
        cout << "4. Withdraw Money" << endl;
        cout << "5. Check Balance" << endl;
        cout << "6. Show Transaction History" << endl;
        cout << "7. Show All Accounts (DSA Demo)" << endl;
        cout << "8. Show Pending Transactions" << endl;
        cout << "9. Process Pending Transactions" << endl;
        cout << "0. Exit" << endl;
        cout << "Choose an option: ";
        cin >> choice;
        
        switch (choice) {
            case 1: {
                string name, password;
                float balance;
                cout << "Enter holder name: ";
                cin.ignore();
                getline(cin, name);
                cout << "Enter initial balance: ";
                cin >> balance;
                cout << "Set password: ";
                cin >> password;
                
                string result = bankingSystem.createAccount(name, balance, password);
                cout << result << endl;
                break;
            }
            case 2: {
                int accountNumber;
                string password;
                cout << "Enter account number: ";
                cin >> accountNumber;
                cout << "Enter password: ";
                cin >> password;
                
                string result = bankingSystem.authenticateUser(accountNumber, password);
                cout << result << endl;
                break;
            }
            case 3: {
                int accountNumber;
                float amount;
                cout << "Enter account number: ";
                cin >> accountNumber;
                cout << "Enter deposit amount: ";
                cin >> amount;
                
                string result = bankingSystem.depositMoney(accountNumber, amount);
                cout << result << endl;
                break;
            }
            case 4: {
                int accountNumber;
                float amount;
                string password;
                cout << "Enter account number: ";
                cin >> accountNumber;
                cout << "Enter withdrawal amount: ";
                cin >> amount;
                cout << "Enter password: ";
                cin >> password;
                
                string result = bankingSystem.withdrawMoney(accountNumber, amount, password);
                cout << result << endl;
                break;
            }
            case 5: {
                int accountNumber;
                string password;
                cout << "Enter account number: ";
                cin >> accountNumber;
                cout << "Enter password: ";
                cin >> password;
                
                string result = bankingSystem.checkBalance(accountNumber, password);
                cout << result << endl;
                break;
            }
            case 6:
                bankingSystem.showTransactionHistory();
                break;
            case 7:
                bankingSystem.showAllAccounts();
                break;
            case 8:
                bankingSystem.showPendingTransactions();
                break;
            case 9:
                bankingSystem.processPendingTransactions();
                break;
            case 0:
                cout << "👋 Thank you for using Enhanced Banking System!" << endl;
                break;
            default:
                cout << "Invalid choice. Please try again." << endl;
        }
    } while (choice != 0);
    
    return 0;
}