#include <iostream>
#include <random>
#include <fstream>
#include <string>
#include <mysql.h>
#include <windows.h>
using namespace std;


bool DATABASE_CONNECTED = false;
MYSQL* mysql_connection = nullptr;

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
        cout << " Checking database connection..." << endl;
        cout << " MySQL Server Status: ";
        
        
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
            cout << " RUNNING" << endl;
            cout << "🔗 Attempting to connect to MySQL database..." << endl;
            
            
            mysql_connection = mysql_init(nullptr);
            if (mysql_connection == nullptr) {
                cout << " Failed to initialize MySQL connection" << endl;
                cout << " CRITICAL ERROR: Cannot proceed without database connection!" << endl;
                exit(1);
            }
            
            
            if (mysql_real_connect(mysql_connection, "127.0.0.1", "root", "root", "mysql", 3306, nullptr, 0) == nullptr) {
                cout << " Failed to connect to MySQL: " << mysql_error(mysql_connection) << endl;
                cout << " CRITICAL ERROR: Cannot proceed without database connection!" << endl;
                mysql_close(mysql_connection);
                mysql_connection = nullptr;
                exit(1);
            }
            
            
            cout << " Executing SQL: CREATE DATABASE IF NOT EXISTS banking_system" << endl;
            if (mysql_query(mysql_connection, "CREATE DATABASE IF NOT EXISTS banking_system")) {
                cout << " Failed to create database: " << mysql_error(mysql_connection) << endl;
                cout << " CRITICAL ERROR: Cannot proceed without database!" << endl;
                mysql_close(mysql_connection);
                mysql_connection = nullptr;
                exit(1);
            }
            
            
            cout << "📝 Executing SQL: USE banking_system" << endl;
            if (mysql_select_db(mysql_connection, "banking_system")) {
                cout << " Failed to select database: " << mysql_error(mysql_connection) << endl;
                cout << " CRITICAL ERROR: Cannot proceed without database!" << endl;
                mysql_close(mysql_connection);
                mysql_connection = nullptr;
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
            
            cout << "📝 Executing SQL: CREATE TABLE IF NOT EXISTS accounts..." << endl;
            if (mysql_query(mysql_connection, createTableSQL)) {
                cout << " Failed to create table: " << mysql_error(mysql_connection) << endl;
                cout << " CRITICAL ERROR: Cannot proceed without table!" << endl;
                mysql_close(mysql_connection);
                mysql_connection = nullptr;
                exit(1);
            }
            
            cout << "Successfully connected to MySQL database!" << endl;
            cout << "  Database: banking_system" << endl;
            cout << "Table: accounts" << endl;
            DATABASE_CONNECTED = true;
        } else {
            cout << " NOT RUNNING" << endl;
            cout << " CRITICAL ERROR: MySQL server is not running!" << endl;
            cout << "Please start MySQL server and try again." << endl;
            exit(1);
        }
    }

    bool saveAccount(int accountNumber, const string& holderName, float balance, const string& password) {
        
        string query = "INSERT INTO accounts (account_number, holder_name, balance, password) VALUES (" +
                      to_string(accountNumber) + ", '" + holderName + "', " + to_string(balance) + ", '" + password + "')";
        
        cout << "📝 Executing SQL: " << query << endl;
        
        if (mysql_query(mysql_connection, query.c_str())) {
            cout << " Error saving account to MySQL: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        cout << " Account saved to MySQL database successfully!" << endl;
        return true;
    }

    bool loadAccount(int accountNumber, string& holderName, float& balance, string& password) {
        
        string query = "SELECT holder_name, balance, password FROM accounts WHERE account_number = " + to_string(accountNumber);
        
        cout << "Executing SQL: " << query << endl;
        
        if (mysql_query(mysql_connection, query.c_str())) {
            cout << " Error loading account from MySQL: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        
        MYSQL_RES* result = mysql_store_result(mysql_connection);
        if (result == nullptr) {
            cout << "Error storing result: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        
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
        
        string query = "UPDATE accounts SET balance = " + to_string(newBalance) + " WHERE account_number = " + to_string(accountNumber);
        
        cout << " Executing SQL: " << query << endl;
        
        if (mysql_query(mysql_connection, query.c_str())) {
            cout << " Error updating balance in MySQL: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        return true;
    }

    bool accountExists(int accountNumber) {
        
        string query = "SELECT COUNT(*) FROM accounts WHERE account_number = " + to_string(accountNumber);
        
        cout << "📝 Executing SQL: " << query << endl;
        
        if (mysql_query(mysql_connection, query.c_str())) {
            cout << " Error checking account existence in MySQL: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        
        MYSQL_RES* result = mysql_store_result(mysql_connection);
        if (result == nullptr) {
            cout << " Error storing result: " << mysql_error(mysql_connection) << endl;
            return false;
        }
        
        MYSQL_ROW row = mysql_fetch_row(result);
        bool exists = false;
        if (row != nullptr) {
            exists = (atoi(row[0]) > 0);
        }
        
        mysql_free_result(result);
        return exists;
    }

    bool isConnected() {
        return DATABASE_CONNECTED;
    }
};


class BankAccount {
public:
    virtual void withdraw(int amount, int ac_num, string enteredPassword) = 0;
    virtual void deposit(int amount, int ac_num, string name) = 0;
    virtual void display_balance(int ac_no, string pass) = 0;
    virtual void create_new_user() = 0;
    
};

class Banking : public BankAccount {
private:
    int account_number;
    string ac_holder_name;
    float balance;
    string password;
    DatabaseManager dbManager;

    bool authenticate(string enteredPassword) {
        return enteredPassword == password;
    }

public:
    Banking() {}

    Banking(int ac_no, string nm, float initial_balance, string pwd) {
        account_number = ac_no;
        ac_holder_name = nm;
        balance = initial_balance;
        password = pwd;
    }

    void withdraw(int amount, int ac_num, string enteredPassword) override {
        if (authenticate(enteredPassword) && ac_num == account_number) {
            if (amount <= balance && amount > 0) {
                balance -= amount;
                // Update balance in database
                dbManager.updateBalance(account_number, balance);
                cout << "Rs." << amount << " withdrawn successfully!" << endl;
            } else {
                cout << "Insufficient Balance" << endl;
            }
        } else {
            cout << "Incorrect Password or Account Number!" << endl;
        }
    }

    void deposit(int amount, int ac_num, string name) override {
        if (ac_num == account_number && name == ac_holder_name) {
            balance += amount;
            
            dbManager.updateBalance(account_number, balance);
            cout << "Balance updated => Rs." << balance << endl;
        } else {
            cout << "Incorrect Credentials" << endl;
        }
    }

    void display_balance(int ac_no, string pass) override {
        if (authenticate(pass) && ac_no == account_number) {
            cout << "Current Balance => Rs." << balance << endl;
        } else {
            cout << "Invalid Credentials" << endl;
        }
    }

    void create_new_user() override {
        cout << "Enter the Account holder Name: ";
        cin.ignore();
        getline(cin, ac_holder_name);

        cout << "Set password: ";
        cin >> password;

        random_device rd;
        mt19937 gen(rd());
        uniform_int_distribution<> distr(1000, 9999);
        
        
        do {
            account_number = distr(gen);
        } while (dbManager.isConnected() && dbManager.accountExists(account_number));

        cout << "Enter Initial Balance: ";
        cin >> balance;

        
        dbManager.saveAccount(account_number, ac_holder_name, balance, password);

        cout << "\n Account Created Successfully!\n";
        cout << "A/c Holder Name: " << ac_holder_name << "\n";
        cout << "A/c Number     : " << account_number << "\n";
        cout << " Note your A/c number and password for login.\n";
    }

    

    int get_account_number(string enteredPassword) {
        if (authenticate(enteredPassword))
            return account_number;
        else
            return -1;
    }

    string get_name() {
        return ac_holder_name;
    }

    string get_password() {
        return password;
    }

    bool loadExistingUser(int ac_num, string enteredPassword) {
        string dbName, dbPassword;
        float dbBalance;
        
        if (dbManager.loadAccount(ac_num, dbName, dbBalance, dbPassword)) {
            if (dbPassword == enteredPassword) {
                account_number = ac_num;
                ac_holder_name = dbName;
                balance = dbBalance;
                password = dbPassword;
                cout << " User loaded successfully!" << endl;
                return true;
            } else {
                cout << " Incorrect password!" << endl;
                return false;
            }
        } else {
            cout << " Account not found!" << endl;
            return false;
        }
    }
};

void show_menu() {
    cout << "\n=== BANKING SYSTEM MENU ===\n";
    cout << "1. Create New User\n";
    cout << "2. Load Existing User\n";
    cout << "3. Deposit\n";
    cout << "4. Withdraw\n";
    cout << "5. Display Balance\n";
    cout << "6. Exit\n";
    cout << "Choose an option: ";
}

int main() {
    Banking user;
    bool is_logged_in = false;
    int choice;

    do {
        show_menu();
        cin >> choice;

        switch (choice) {
        case 1:
            user.create_new_user();
            
            is_logged_in = true;
            break;

        case 2:
            {
                int ac_num;
                string password;
                cout << "Enter your Account Number: ";
                cin >> ac_num;
                cout << "Enter your Password: ";
                cin >> password;
                
                is_logged_in = user.loadExistingUser(ac_num, password);
            }
            break;

        case 3:
            if (is_logged_in) {
                int amt, ac;
                string name;
                cout << "Enter your A/c number: ";
                cin >> ac;
                cout << "Enter your name: ";
                cin.ignore();
                getline(cin, name);
                cout << "Enter amount to deposit: ";
                cin >> amt;
                user.deposit(amt, ac, name);
            } else {
                cout << " Load or create a user first.\n";
            }
            break;

        case 4:
            if (is_logged_in) {
                int amt, ac;
                string pass;
                cout << "Enter your A/c number: ";
                cin >> ac;
                cout << "Enter your password: ";
                cin >> pass;
                cout << "Enter amount to withdraw: ";
                cin >> amt;
                user.withdraw(amt, ac, pass);
            } else {
                cout << "Load or create a user first.\n";
            }
            break;

        case 5:
            if (is_logged_in) {
                int ac;
                string pass;
                cout << "Enter your A/c number: ";
                cin >> ac;
                cout << "Enter your password: ";
                cin >> pass;
                user.display_balance(ac, pass);
            } else {
                cout << "Load or create a user first.\n";
            }
            break;

        case 6:
            cout << "👋 Exiting... Have a nice day!\n";
            break;

        default:
            cout << "Invalid choice. Try again.\n";
        }

    } while (choice != 6);

    return 0;
}
