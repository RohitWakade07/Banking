# Enhanced Banking System - DSA & OOP Integration

## 🏦 Project Overview
This enhanced banking system demonstrates advanced **Data Structures & Algorithms (DSA)** concepts and **Object-Oriented Programming (OOP)** principles, integrated with a modern GUI frontend and robust MySQL backend.

## 🔧 DSA Components Implemented

### 1. **LinkedList** - Account Storage
- **Purpose**: Dynamic storage of user accounts in memory
- **Operations**: 
  - `insert()` - O(1) insertion at head
  - `search()` - O(n) linear search by account number
  - `updateBalance()` - O(n) balance modification
  - `remove()` - O(n) account deletion
  - `displayAll()` - O(n) traverse and display all accounts
- **Benefits**: Dynamic memory management, efficient insertion/deletion

### 2. **Stack** - Transaction History
- **Purpose**: LIFO storage of recent transactions for audit trail
- **Operations**:
  - `push()` - Add new transaction (O(1))
  - `pop()` - Remove latest transaction (O(1))
  - `peek()` - View latest transaction without removal (O(1))
  - `displayHistory()` - Show recent transaction history
- **Features**: 
  - Fixed size limit (100 transactions)
  - Automatic oldest transaction removal when full
  - Timestamp and transaction ID generation

### 3. **Queue** - Pending Transactions
- **Purpose**: FIFO processing of pending/delayed transactions
- **Operations**:
  - `enqueue()` - Add transaction to end (O(1))
  - `dequeue()` - Remove transaction from front (O(1))
  - `getFront()` - View next transaction (O(1))
  - `displayPending()` - Show all pending transactions
- **Use Cases**: Batch processing, delayed operations, system maintenance

## 🎯 OOP Principles Demonstrated

### 1. **Inheritance**
```cpp
class BankAccount {  // Abstract Base Class
public:
    virtual void withdraw() = 0;
    virtual void deposit() = 0;
    virtual void display_balance() = 0;
    virtual void create_new_user() = 0;
};

class Banking : public BankAccount {  // Concrete Implementation
    // Implements all virtual methods
};
```

### 2. **Encapsulation**
- Private member variables with controlled access
- Data hiding with authentication methods
- Protected database operations

### 3. **Abstraction**
- Abstract BankAccount interface
- Hidden implementation details in DSA operations
- Clean separation between frontend/backend

### 4. **Polymorphism**
- Virtual function implementations
- Method overriding in derived classes
- Runtime polymorphic behavior

## 🏗️ System Architecture

```
┌─────────────────────┐
│   Python GUI        │
│  (banking_gui.py)   │
└──────────┬──────────┘
           │ Command Line Interface
           ▼
┌─────────────────────┐
│  C++ Backend        │
│(banking_enhanced.cpp)│
├─────────────────────┤
│  LinkedList Storage │
│  Stack History      │
│  Queue Processing   │
└──────────┬──────────┘
           │ MySQL Connector
           ▼
┌─────────────────────┐
│   MySQL Database    │
│  (Persistent Data)  │
└─────────────────────┘
```

## 🚀 Key Features

### DSA Integration:
- ✅ **LinkedList** for dynamic account management
- ✅ **Stack** for transaction history with LIFO access
- ✅ **Queue** for pending transaction processing
- ✅ Memory-efficient operations with proper cleanup
- ✅ Real-time transaction logging and tracking

### OOP Design:
- ✅ **Abstract base classes** for banking operations
- ✅ **Inheritance hierarchy** with proper method overriding
- ✅ **Encapsulation** of sensitive banking data
- ✅ **Polymorphic behavior** through virtual functions
- ✅ **Constructor/Destructor** for proper resource management

### Backend-Frontend Communication:
- ✅ **Command-line arguments** for GUI integration
- ✅ **Standardized response format** (SUCCESS|data / ERROR|message)
- ✅ **Multiple operation modes** (Interactive/GUI)
- ✅ **Real-time database synchronization**

## 📋 Available Commands (GUI Integration)

### Command Syntax:
```bash
banking_enhanced.exe [COMMAND] [PARAMETERS]
```

### Supported Commands:
1. **CREATE_ACCOUNT** name balance password
   ```bash
   banking_enhanced.exe CREATE_ACCOUNT "John Doe" 1000.50 "password123"
   ```

2. **LOGIN** account_number password
   ```bash
   banking_enhanced.exe LOGIN 1234 "password123"
   ```

3. **DEPOSIT** account_number amount
   ```bash
   banking_enhanced.exe DEPOSIT 1234 250.75
   ```

4. **WITHDRAW** account_number amount password
   ```bash
   banking_enhanced.exe WITHDRAW 1234 100.00 "password123"
   ```

5. **BALANCE** account_number password
   ```bash
   banking_enhanced.exe BALANCE 1234 "password123"
   ```

6. **ACCOUNT_INFO** account_number
   ```bash
   banking_enhanced.exe ACCOUNT_INFO 1234
   ```

## 🔍 DSA Operations Demo

### LinkedList Operations:
```cpp
// Insert new account - O(1)
accounts.insert(1234, "John Doe", 1000.50, "password");

// Search account - O(n)
AccountNode* account = accounts.search(1234);

// Update balance - O(n)
accounts.updateBalance(1234, 1250.75);

// Display all - O(n)
accounts.displayAll();
```

### Stack Operations:
```cpp
// Push transaction - O(1)
TransactionRecord txn(1234, "DEPOSIT", 250.75, "Cash deposit");
transactionHistory.push(txn);

// View recent history - O(k) where k = count
transactionHistory.displayHistory(10);
```

### Queue Operations:
```cpp
// Enqueue pending transaction - O(1)
TransactionRecord pending(1234, "TRANSFER", 500.00, "Pending transfer");
pendingTransactions.enqueue(pending);

// Process pending - O(1) per transaction
pendingTransactions.dequeue();
```

## 🛠️ Compilation & Setup

### Prerequisites:
- **MySQL Server 8.0** (running on localhost:3306)
- **MinGW/GCC** compiler with C++ support
- **Python 3.x** with CustomTkinter

### Compilation:
```bash
g++ -I"C:\Program Files\MySQL\MySQL Server 8.0\include" \
    -L"C:\Program Files\MySQL\MySQL Server 8.0\lib" \
    banking_enhanced.cpp -lmysql -o banking_enhanced.exe
```

### Runtime Requirements:
```bash
copy "C:\Program Files\MySQL\MySQL Server 8.0\lib\libmysql.dll" .
```

## 📊 Performance Analysis

### Time Complexities:
| Operation | LinkedList | Stack | Queue | Database |
|-----------|------------|-------|-------|----------|
| Insert    | O(1)       | O(1)  | O(1)  | O(log n) |
| Search    | O(n)       | O(1)  | O(1)  | O(log n) |
| Delete    | O(n)       | O(1)  | O(1)  | O(log n) |
| Update    | O(n)       | N/A   | N/A   | O(log n) |

### Space Complexities:
- **LinkedList**: O(n) where n = number of accounts
- **Stack**: O(k) where k = transaction history size (max 100)
- **Queue**: O(m) where m = pending transactions
- **Total Memory**: O(n + k + m)

## 🎮 Usage Examples

### Interactive Mode:
```bash
.\banking_enhanced.exe
# Provides full menu-driven interface
# Shows DSA operations in real-time
# Demonstrates all banking features
```

### GUI Mode (via Python frontend):
```bash
python banking_gui.py
# Professional GUI interface
# Real-time backend communication
# Enhanced user experience
```

### Command Mode (for automation):
```bash
# Create account
.\banking_enhanced.exe CREATE_ACCOUNT "Alice Smith" 2500.00 "secure123"

# Login and check balance
.\banking_enhanced.exe LOGIN 1234 "secure123"
.\banking_enhanced.exe BALANCE 1234 "secure123"

# Perform transactions
.\banking_enhanced.exe DEPOSIT 1234 500.00
.\banking_enhanced.exe WITHDRAW 1234 200.00 "secure123"
```

## 🎯 Educational Value

This project demonstrates:

### DSA Concepts:
- **Dynamic Memory Management** with proper allocation/deallocation
- **Linear Data Structures** (LinkedList, Stack, Queue)
- **Algorithm Analysis** with time/space complexity considerations
- **Real-world Applications** of abstract data structures

### OOP Principles:
- **Abstraction** through interfaces and abstract classes
- **Encapsulation** with private data and controlled access
- **Inheritance** with proper base/derived class relationships
- **Polymorphism** through virtual functions and method overriding

### System Design:
- **Modular Architecture** with clear separation of concerns
- **Inter-process Communication** between GUI and backend
- **Database Integration** with persistent storage
- **Error Handling** and data validation

## 🏆 Advanced Features

1. **Transaction Tracking**: Every operation logged in stack-based history
2. **Pending Operations**: Queue-based batch processing simulation
3. **Memory Management**: Proper cleanup with destructors
4. **Multi-mode Operation**: Interactive, GUI, and command-line interfaces
5. **Real-time Sync**: LinkedList ↔ Database synchronization
6. **Professional GUI**: Enhanced frontend with modern CustomTkinter
7. **Robust Error Handling**: Comprehensive validation and error responses
8. **Scalable Design**: Easy to extend with additional DSA structures

---

## 💡 Future Enhancements

- **Binary Search Tree** for faster account lookups (O(log n))
- **Hash Table** for constant-time account access (O(1))
- **Priority Queue** for VIP customer transaction processing
- **Graph Algorithms** for fraud detection patterns
- **Sorting Algorithms** for account/transaction organization

This enhanced banking system serves as an excellent demonstration of how DSA concepts and OOP principles can be effectively combined to create a real-world application with both educational value and practical functionality.