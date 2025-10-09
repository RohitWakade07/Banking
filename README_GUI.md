# Banking Management System - GUI Version

A comprehensive banking management system with both administrator and customer interfaces, built with CustomTkinter and designed to integrate with the C++ backend.

## Features

### 🏛️ Bank Administrator Features
- **Account Management**: Create, search, freeze, and delete accounts
- **Transaction Monitoring**: View and filter all bank transactions
- **System Reports**: Generate daily, monthly, and account summary reports
- **Real-time Dashboard**: Monitor system status and activity

### 👤 Bank Customer Features
- **Account Overview**: View balance and recent transactions
- **Transaction History**: Complete transaction history with filtering
- **Money Transfer**: Transfer money to other accounts
- **Account Settings**: Change password and manage account preferences
- **Quick Actions**: Deposit, withdraw, and transfer money

## Prerequisites

1. **Python 3.7+** installed on your system
2. **C++ Backend** (`banking_mysql_cli.exe`) compiled and ready
3. **MySQL Server** running with the banking database

## Installation & Setup

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Ensure Backend is Ready
- Make sure `banking_mysql_cli.exe` is compiled and working
- Verify MySQL server is running
- Test backend connection manually

### 3. Run the Application

#### Option A: Using Batch File (Recommended)
```bash
run_gui.bat
```

#### Option B: Manual Execution
```bash
python banking_gui.py
```

## Usage

### Administrator Login
- **Username**: `admin`
- **Password**: `admin123`

### Customer Login
- **Account Number**: Use any numeric account number (e.g., `1234`)
- **Password**: Use any password (demo mode)

## GUI Components

### Main Interface
- **Bank Administrator**: Access admin dashboard with full system control
- **Bank Customer**: Access customer dashboard with account management

### Administrator Dashboard
1. **Account Management Tab**
   - Search accounts by number
   - Create new accounts
   - Freeze/delete accounts
   - View account details

2. **Transaction Monitoring Tab**
   - Filter transactions by date range
   - Filter by account number
   - View all bank transactions
   - Export transaction data

3. **System Reports Tab**
   - Daily transaction reports
   - Monthly summaries
   - Account statistics
   - System performance metrics

### Customer Dashboard
1. **Account Overview Tab**
   - Current balance display
   - Quick action buttons (Deposit, Withdraw, Transfer)
   - Recent transactions list

2. **Transactions Tab**
   - Complete transaction history
   - Date range filtering
   - Export functionality

3. **Transfer Money Tab**
   - Transfer to other accounts
   - Amount and description input
   - Transfer confirmation

4. **Settings Tab**
   - Change account password
   - Account preferences

## Backend Integration

The GUI communicates with the C++ backend through:
- **Subprocess calls** to `banking_mysql_cli.exe`
- **Input redirection** for user commands
- **Output parsing** for results and status

### Backend Commands Used
- **Account Creation**: `1` - Create new account
- **Account Login**: `2` - Load existing account
- **Deposit**: `3` - Deposit money
- **Withdraw**: `4` - Withdraw money
- **Transfer**: `5` - Transfer money
- **Exit**: `6` - Exit application

## Customization

### Themes
The application uses CustomTkinter's dark theme by default. You can modify the theme in `banking_gui.py`:

```python
# Change appearance mode
ctk.set_appearance_mode("light")  # or "dark" or "system"

# Change color theme
ctk.set_default_color_theme("green")  # or "blue" or "dark-blue"
```

### Backend Path
Update the backend executable path in the `BankingGUI` class:

```python
self.backend_exe = "your_backend_executable.exe"
```

## Troubleshooting

### Common Issues

1. **Backend Not Found**
   - Ensure `banking_mysql_cli.exe` is in the same directory
   - Check if the executable is compiled correctly

2. **MySQL Connection Failed**
   - Verify MySQL server is running
   - Check database credentials
   - Ensure database and tables exist

3. **GUI Not Starting**
   - Install CustomTkinter: `pip install customtkinter`
   - Check Python version (3.7+ required)
   - Verify all dependencies are installed

4. **Permission Errors**
   - Run as administrator if needed
   - Check file permissions
   - Ensure no other processes are using the files

### Debug Mode
To enable debug output, modify the `call_backend` method to print stdout/stderr:

```python
def call_backend(self, command, input_data=""):
    # ... existing code ...
    print(f"Backend stdout: {stdout}")
    print(f"Backend stderr: {stderr}")
    return stdout, stderr
```

## File Structure

```
banking/
├── banking_gui.py          # Main GUI application
├── banking_mysql_cli.exe   # C++ backend executable
├── requirements.txt        # Python dependencies
├── run_gui.bat            # Batch file to run GUI
├── README_GUI.md          # This documentation
└── input.txt              # Temporary input file (auto-generated)
```

## Security Notes

- This is a demo application with basic authentication
- In production, implement proper encryption and security measures
- Use secure password hashing
- Implement proper session management
- Add input validation and sanitization

## Future Enhancements

- **Real-time Updates**: WebSocket integration for live updates
- **Advanced Security**: Multi-factor authentication, encryption
- **Mobile Support**: Responsive design for mobile devices
- **API Integration**: REST API for backend communication
- **Advanced Reporting**: Charts, graphs, and analytics
- **Audit Logging**: Complete audit trail of all operations
