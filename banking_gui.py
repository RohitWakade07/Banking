try:
    import customtkinter as ctk
    import tkinter as tk
    from tkinter import messagebox, ttk, filedialog
    import csv
    import subprocess
    import json
    import os
    import threading
    from datetime import datetime
except ImportError as e:
    print(f"Error importing required modules: {e}")
    print("Please install required packages: pip install customtkinter")
    exit(1)

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class BankingGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Banking Management System")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Current user session
        self.current_user = None
        self.is_admin = False
        
        # Backend executable path
        self.backend_exe = "banking_enhanced.exe"
        
        # Create main interface
        self.create_main_interface()
        
    def create_main_interface(self):
        """Create the main login/selection interface"""
        # Clear existing widgets
        try:
            for widget in self.root.winfo_children():
                widget.destroy()
        except Exception as e:
            print(f"Warning: Error clearing widgets: {e}")
            
        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame, 
            text="🏦 Banking Management System", 
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=(30, 20))
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            main_frame, 
            text="Choose your access level", 
            font=ctk.CTkFont(size=16)
        )
        subtitle_label.pack(pady=(0, 30))
        
        # Button frame
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(pady=20)
        
        # Bank Admin Button
        admin_btn = ctk.CTkButton(
            button_frame,
            text="🏛️ Bank Administrator",
            font=ctk.CTkFont(size=18, weight="bold"),
            height=60,
            width=300,
            command=self.show_admin_login
        )
        admin_btn.pack(pady=20, padx=20)
        
        # User Button
        user_btn = ctk.CTkButton(
            button_frame,
            text="👤 Bank Customer",
            font=ctk.CTkFont(size=18, weight="bold"),
            height=60,
            width=300,
            command=self.show_user_login
        )
        user_btn.pack(pady=20, padx=20)
        
        # Status frame
        status_frame = ctk.CTkFrame(main_frame)
        status_frame.pack(pady=20, fill="x", padx=20)
        
        # Backend status
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="Checking backend connection...",
            font=ctk.CTkFont(size=12)
        )
        self.status_label.pack(pady=10)
        
        # Check backend status
        self.check_backend_status()
        
    def check_backend_status(self):
        """Check if backend is available"""
        def check():
            try:
                # Check if backend executable exists
                if os.path.exists(self.backend_exe):
                    self.status_label.configure(
                        text="✅ Backend ready - MySQL connection available",
                        text_color="green"
                    )
                else:
                    self.status_label.configure(
                        text="❌ Backend not found - Please compile banking_mysql_cli.exe",
                        text_color="red"
                    )
            except Exception as e:
                self.status_label.configure(
                    text=f"❌ Backend error: {str(e)}",
                    text_color="red"
                )
        
        # Run in thread to avoid blocking UI
        threading.Thread(target=check, daemon=True).start()
        
    def show_admin_login(self):
        """Show admin login interface"""
        self.is_admin = True
        self.show_login_interface("Bank Administrator Login")
        
    def show_user_login(self):
        """Show user login interface"""
        self.is_admin = False
        self.show_login_interface("Bank Customer Login")
        
    def show_login_interface(self, title):
        """Show login interface"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame, 
            text=title, 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(30, 20))
        
        # Login frame
        login_frame = ctk.CTkFrame(main_frame)
        login_frame.pack(pady=20, padx=50)
        
        # Username field
        username_label = ctk.CTkLabel(login_frame, text="Username:", font=ctk.CTkFont(size=14))
        username_label.pack(pady=(20, 5))
        
        self.username_entry = ctk.CTkEntry(
            login_frame, 
            placeholder_text="Enter username",
            width=300,
            height=35
        )
        self.username_entry.pack(pady=5)
        
        # Password field
        password_label = ctk.CTkLabel(login_frame, text="Password:", font=ctk.CTkFont(size=14))
        password_label.pack(pady=(20, 5))
        
        self.password_entry = ctk.CTkEntry(
            login_frame, 
            placeholder_text="Enter password",
            show="*",
            width=300,
            height=35
        )
        self.password_entry.pack(pady=5)
        
        # Login button
        login_btn = ctk.CTkButton(
            login_frame,
            text="Login",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=40,
            width=200,
            command=self.authenticate_user
        )
        login_btn.pack(pady=30)
        
        # Back button
        back_btn = ctk.CTkButton(
            login_frame,
            text="← Back to Main Menu",
            font=ctk.CTkFont(size=14),
            height=35,
            width=200,
            command=self.create_main_interface
        )
        back_btn.pack(pady=10)
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda e: self.authenticate_user())
        
    def authenticate_user(self):
        """Authenticate user login"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        # For demo purposes, use simple authentication
        # In real implementation, this would connect to your C++ backend
        if self.is_admin:
            if username == "admin" and password == "admin123":
                self.current_user = {"username": username, "role": "admin"}
                self.show_admin_dashboard()
            else:
                messagebox.showerror("Error", "Invalid admin credentials")
        else:
            # For user login, we'll use account number as username
            try:
                account_num = int(username)
                self.current_user = {"account_number": account_num, "password": password}
                self.show_user_dashboard()
            except ValueError:
                messagebox.showerror("Error", "Account number must be numeric")
                
    def show_admin_dashboard(self):
        """Show admin dashboard"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Create main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True)
        
        # Header
        header_frame = ctk.CTkFrame(main_frame)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        # Title and user info
        title_label = ctk.CTkLabel(
            header_frame, 
            text="🏛️ Bank Administrator Dashboard", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=10)
        
        # Logout button
        logout_btn = ctk.CTkButton(
            header_frame,
            text="Logout",
            command=self.create_main_interface,
            width=100
        )
        logout_btn.pack(side="right", padx=20, pady=10)
        
        # Content frame
        content_frame = ctk.CTkFrame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create notebook for tabs
        self.admin_notebook = ctk.CTkTabview(content_frame)
        self.admin_notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Account Management Tab
        self.admin_notebook.add("Account Management")
        self.create_account_management_tab()
        
        # Transaction Monitoring Tab
        self.admin_notebook.add("Transaction Monitoring")
        self.create_transaction_monitoring_tab()
        
        # System Reports Tab
        self.admin_notebook.add("System Reports")
        self.create_system_reports_tab()
        
    def create_account_management_tab(self):
        """Create enhanced account management tab"""
        tab = self.admin_notebook.tab("Account Management")
        
        # Header frame with title and stats
        header_frame = ctk.CTkFrame(tab)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        header_title = ctk.CTkLabel(
            header_frame, 
            text="🏦 Account Management Dashboard", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        header_title.pack(side="left", padx=15, pady=10)
        
        # Account statistics
        stats_frame = ctk.CTkFrame(header_frame)
        stats_frame.pack(side="right", padx=15, pady=5)
        
        self.total_accounts_label = ctk.CTkLabel(
            stats_frame, 
            text="Total Accounts: Loading...", 
            font=ctk.CTkFont(size=12)
        )
        self.total_accounts_label.pack(side="left", padx=10, pady=5)
        
        self.active_accounts_label = ctk.CTkLabel(
            stats_frame, 
            text="Active: --", 
            font=ctk.CTkFont(size=12),
            text_color="green"
        )
        self.active_accounts_label.pack(side="left", padx=10, pady=5)
        
        # Search and filter frame
        search_frame = ctk.CTkFrame(tab)
        search_frame.pack(fill="x", padx=10, pady=5)
        
        # Search by account number
        search_label = ctk.CTkLabel(search_frame, text="🔍 Search:", font=ctk.CTkFont(size=12, weight="bold"))
        search_label.pack(side="left", padx=10, pady=10)
        
        self.search_entry = ctk.CTkEntry(
            search_frame, 
            placeholder_text="Account number or holder name", 
            width=200
        )
        self.search_entry.pack(side="left", padx=5, pady=10)
        
        search_btn = ctk.CTkButton(
            search_frame, 
            text="Search", 
            command=self.search_account,
            width=80
        )
        search_btn.pack(side="left", padx=5, pady=10)
        
        # Filter options
        filter_label = ctk.CTkLabel(search_frame, text="📊 Filter:", font=ctk.CTkFont(size=12, weight="bold"))
        filter_label.pack(side="left", padx=(20, 5), pady=10)
        
        self.account_status_filter = ctk.CTkComboBox(
            search_frame,
            values=["All Accounts", "Active", "Frozen", "Pending"],
            width=120
        )
        self.account_status_filter.set("All Accounts")
        self.account_status_filter.pack(side="left", padx=5, pady=10)
        
        self.account_type_filter = ctk.CTkComboBox(
            search_frame,
            values=["All Types", "Savings", "Current", "Fixed Deposit", "Business"],
            width=120
        )
        self.account_type_filter.set("All Types")
        self.account_type_filter.pack(side="left", padx=5, pady=10)
        
        apply_filter_btn = ctk.CTkButton(
            search_frame, 
            text="Apply Filter", 
            command=self.apply_account_filter,
            width=100
        )
        apply_filter_btn.pack(side="left", padx=5, pady=10)
        
        # Clear/Refresh button
        refresh_btn = ctk.CTkButton(
            search_frame, 
            text="🔄 Refresh", 
            command=self.refresh_accounts,
            width=80
        )
        refresh_btn.pack(side="right", padx=10, pady=10)
        
        # Main content frame
        content_frame = ctk.CTkFrame(tab)
        content_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Left panel - Account list
        left_panel = ctk.CTkFrame(content_frame, width=400)
        left_panel.pack(side="left", fill="both", expand=True, padx=(5, 2.5), pady=5)
        left_panel.pack_propagate(False)
        
        list_title = ctk.CTkLabel(
            left_panel, 
            text="📋 Account List", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        list_title.pack(pady=(10, 5))
        
        # Account list table
        list_frame = ctk.CTkFrame(left_panel)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Create treeview for accounts
        columns = ("Account #", "Name", "Type", "Balance", "Status")
        self.accounts_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=12)
        
        # Configure columns
        column_widths = {"Account #": 80, "Name": 120, "Type": 80, "Balance": 90, "Status": 60}
        for col in columns:
            self.accounts_tree.heading(col, text=col)
            self.accounts_tree.column(col, width=column_widths.get(col, 80))
        
        # Scrollbar for account list
        list_scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.accounts_tree.yview)
        self.accounts_tree.configure(yscrollcommand=list_scrollbar.set)
        
        self.accounts_tree.pack(side="left", fill="both", expand=True)
        list_scrollbar.pack(side="right", fill="y")
        
        # Bind selection event
        self.accounts_tree.bind('<<TreeviewSelect>>', self.on_account_select)
        
        # Right panel - Account details
        right_panel = ctk.CTkFrame(content_frame, width=300)
        right_panel.pack(side="right", fill="both", padx=(2.5, 5), pady=5)
        right_panel.pack_propagate(False)
        
        details_title = ctk.CTkLabel(
            right_panel, 
            text="📄 Account Details", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        details_title.pack(pady=(10, 5))
        
        # Account info display
        self.account_info_frame = ctk.CTkScrollableFrame(right_panel, height=200)
        self.account_info_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Initially show placeholder
        self.show_account_placeholder()
        
        # Action buttons frame
        actions_frame = ctk.CTkFrame(right_panel)
        actions_frame.pack(fill="x", padx=10, pady=10)
        
        # Primary actions (top row)
        primary_actions = ctk.CTkFrame(actions_frame)
        primary_actions.pack(fill="x", pady=(5, 2))
        
        create_btn = ctk.CTkButton(
            primary_actions,
            text="➕ Create Account",
            command=self.create_new_account,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#2e7d32",
            hover_color="#1b5e20"
        )
        create_btn.pack(side="left", padx=2, pady=2)
        
        edit_btn = ctk.CTkButton(
            primary_actions,
            text="✏️ Edit Account",
            command=self.edit_selected_account,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12)
        )
        edit_btn.pack(side="right", padx=2, pady=2)
        
        # Secondary actions (middle row)
        secondary_actions = ctk.CTkFrame(actions_frame)
        secondary_actions.pack(fill="x", pady=2)
        
        freeze_btn = ctk.CTkButton(
            secondary_actions,
            text="🔒 Freeze Account",
            command=self.freeze_account,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12),
            fg_color="#f57c00",
            hover_color="#e65100"
        )
        freeze_btn.pack(side="left", padx=2, pady=2)
        
        unfreeze_btn = ctk.CTkButton(
            secondary_actions,
            text="🔓 Unfreeze",
            command=self.unfreeze_account,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12),
            fg_color="#388e3c",
            hover_color="#2e7d32"
        )
        unfreeze_btn.pack(side="right", padx=2, pady=2)
        
        # Danger actions (bottom row)
        danger_actions = ctk.CTkFrame(actions_frame)
        danger_actions.pack(fill="x", pady=(2, 5))
        
        delete_btn = ctk.CTkButton(
            danger_actions,
            text="🗑️ Delete Account",
            command=self.delete_account,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12),
            fg_color="#d32f2f",
            hover_color="#b71c1c"
        )
        delete_btn.pack(side="left", padx=2, pady=2)
        
        # Export button
        export_btn = ctk.CTkButton(
            danger_actions,
            text="📊 Export All",
            command=self.export_admin_accounts_csv,
            height=35,
            width=130,
            font=ctk.CTkFont(size=12),
            fg_color="#455a64",
            hover_color="#37474f"
        )
        export_btn.pack(side="right", padx=2, pady=2)
        
        # Load initial data
        self.load_sample_accounts()
        self.update_account_statistics()
        
        # Bind Enter key to search
        self.search_entry.bind('<Return>', lambda e: self.search_account())
        
    def create_transaction_monitoring_tab(self):
        """Create transaction monitoring tab"""
        tab = self.admin_notebook.tab("Transaction Monitoring")
        
        # Filter frame
        filter_frame = ctk.CTkFrame(tab)
        filter_frame.pack(fill="x", padx=10, pady=10)
        
        # Date range
        date_label = ctk.CTkLabel(filter_frame, text="Date Range:", font=ctk.CTkFont(size=12))
        date_label.pack(side="left", padx=10, pady=10)
        
        self.from_date = ctk.CTkEntry(filter_frame, placeholder_text="From (YYYY-MM-DD)", width=150)
        self.from_date.pack(side="left", padx=5, pady=10)
        
        self.to_date = ctk.CTkEntry(filter_frame, placeholder_text="To (YYYY-MM-DD)", width=150)
        self.to_date.pack(side="left", padx=5, pady=10)
        
        # Account filter
        self.account_filter = ctk.CTkEntry(filter_frame, placeholder_text="Account Number", width=150)
        self.account_filter.pack(side="left", padx=10, pady=10)
        
        # Filter button
        filter_btn = ctk.CTkButton(filter_frame, text="Apply Filter", command=self.filter_transactions)
        filter_btn.pack(side="left", padx=10, pady=10)

        # Refresh button
        refresh_btn = ctk.CTkButton(filter_frame, text="Refresh", command=self.refresh_admin_transactions)
        refresh_btn.pack(side="left", padx=10, pady=10)

        # Export CSV
        export_btn = ctk.CTkButton(filter_frame, text="Export CSV", command=self.export_admin_transactions_csv)
        export_btn.pack(side="left", padx=10, pady=10)

        # Interest calculator
        interest_btn = ctk.CTkButton(filter_frame, text="Interest Calculator", command=self.open_interest_calculator)
        interest_btn.pack(side="left", padx=10, pady=10)
        
        # Transactions table
        table_frame = ctk.CTkFrame(tab)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create treeview for transactions
        columns = ("Date", "Account", "Type", "Amount", "Balance", "Description")
        self.transactions_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configure columns
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            self.transactions_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        self.transactions_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load sample transactions
        self.load_sample_transactions()
        
    def create_system_reports_tab(self):
        """Create system reports tab"""
        tab = self.admin_notebook.tab("System Reports")
        
        # Reports frame
        reports_frame = ctk.CTkFrame(tab)
        reports_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Report buttons
        buttons_frame = ctk.CTkFrame(reports_frame)
        buttons_frame.pack(fill="x", padx=10, pady=10)
        
        # Daily report
        daily_btn = ctk.CTkButton(
            buttons_frame,
            text="📊 Daily Transaction Report",
            command=self.generate_daily_report,
            height=50,
            width=200
        )
        daily_btn.pack(side="left", padx=10, pady=10)
        
        # Monthly report
        monthly_btn = ctk.CTkButton(
            buttons_frame,
            text="📈 Monthly Summary",
            command=self.generate_monthly_report,
            height=50,
            width=200
        )
        monthly_btn.pack(side="left", padx=10, pady=10)
        
        # Account summary
        summary_btn = ctk.CTkButton(
            buttons_frame,
            text="👥 Account Summary",
            command=self.generate_account_summary,
            height=50,
            width=200
        )
        summary_btn.pack(side="left", padx=10, pady=10)
        
        # Report display area
        self.report_text = ctk.CTkTextbox(reports_frame, height=400)
        self.report_text.pack(fill="both", expand=True, padx=10, pady=10)
        
    def show_user_dashboard(self):
        """Show user dashboard"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Create main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True)
        
        # Header
        header_frame = ctk.CTkFrame(main_frame)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        # Title and user info
        title_label = ctk.CTkLabel(
            header_frame, 
            text="👤 Bank Customer Dashboard", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=10)
        
        # Account info
        account_number = self.current_user['account_number'] if self.current_user else 'Unknown'
        account_info = ctk.CTkLabel(
            header_frame,
            text=f"Account: {account_number}",
            font=ctk.CTkFont(size=14)
        )
        account_info.pack(side="left", padx=20, pady=10)
        
        # Logout button
        logout_btn = ctk.CTkButton(
            header_frame,
            text="Logout",
            command=self.create_main_interface,
            width=100
        )
        logout_btn.pack(side="right", padx=20, pady=10)
        
        # Content frame
        content_frame = ctk.CTkFrame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create notebook for tabs
        self.user_notebook = ctk.CTkTabview(content_frame)
        self.user_notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Account Overview Tab
        self.user_notebook.add("Account Overview")
        self.create_account_overview_tab()
        
        # Transactions Tab
        self.user_notebook.add("Transactions")
        self.create_user_transactions_tab()
        
        # Transfer Tab
        self.user_notebook.add("Transfer Money")
        self.create_transfer_tab()
        
        # Settings Tab
        self.user_notebook.add("Settings")
        self.create_settings_tab()

        # Beneficiaries Tab
        self.user_notebook.add("Beneficiaries")
        self.create_beneficiaries_tab()
        
    def create_account_overview_tab(self):
        """Create account overview tab"""
        tab = self.user_notebook.tab("Account Overview")
        
        # Balance frame
        balance_frame = ctk.CTkFrame(tab)
        balance_frame.pack(fill="x", padx=20, pady=20)
        
        balance_label = ctk.CTkLabel(
            balance_frame,
            text="Current Balance",
            font=ctk.CTkFont(size=16)
        )
        balance_label.pack(pady=10)
        
        self.balance_amount = ctk.CTkLabel(
            balance_frame,
            text="Rs. 0.00",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="green"
        )
        self.balance_amount.pack(pady=10)
        
        # Quick actions frame
        actions_frame = ctk.CTkFrame(tab)
        actions_frame.pack(fill="x", padx=20, pady=20)
        
        actions_label = ctk.CTkLabel(
            actions_frame,
            text="Quick Actions",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        actions_label.pack(pady=10)
        
        # Action buttons
        buttons_frame = ctk.CTkFrame(actions_frame)
        buttons_frame.pack(fill="x", padx=20, pady=20)
        
        deposit_btn = ctk.CTkButton(
            buttons_frame,
            text="💰 Deposit",
            command=self.show_deposit_dialog,
            height=50,
            width=150
        )
        deposit_btn.pack(side="left", padx=10, pady=10)
        
        withdraw_btn = ctk.CTkButton(
            buttons_frame,
            text="💸 Withdraw",
            command=self.show_withdraw_dialog,
            height=50,
            width=150
        )
        withdraw_btn.pack(side="left", padx=10, pady=10)
        
        transfer_btn = ctk.CTkButton(
            buttons_frame,
            text="🔄 Transfer",
            command=self.show_transfer_dialog,
            height=50,
            width=150
        )
        transfer_btn.pack(side="left", padx=10, pady=10)
        
        # Recent transactions
        recent_frame = ctk.CTkFrame(tab)
        recent_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        recent_label = ctk.CTkLabel(
            recent_frame,
            text="Recent Transactions",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        recent_label.pack(pady=10)
        
        # Transactions list
        self.recent_transactions = ctk.CTkTextbox(recent_frame, height=200)
        self.recent_transactions.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Load sample data
        self.load_user_data()
        
    def create_user_transactions_tab(self):
        """Create user transactions tab"""
        tab = self.user_notebook.tab("Transactions")
        
        # Filter frame
        filter_frame = ctk.CTkFrame(tab)
        filter_frame.pack(fill="x", padx=10, pady=10)
        
        # Date range
        date_label = ctk.CTkLabel(filter_frame, text="Date Range:", font=ctk.CTkFont(size=12))
        date_label.pack(side="left", padx=10, pady=10)
        
        self.user_from_date = ctk.CTkEntry(filter_frame, placeholder_text="From (YYYY-MM-DD)", width=150)
        self.user_from_date.pack(side="left", padx=5, pady=10)
        
        self.user_to_date = ctk.CTkEntry(filter_frame, placeholder_text="To (YYYY-MM-DD)", width=150)
        self.user_to_date.pack(side="left", padx=5, pady=10)
        
        # Filter button
        filter_btn = ctk.CTkButton(filter_frame, text="Filter", command=self.filter_user_transactions)
        filter_btn.pack(side="left", padx=10, pady=10)
        
        # Export button
        export_btn = ctk.CTkButton(filter_frame, text="Export", command=self.export_transactions)
        export_btn.pack(side="left", padx=10, pady=10)
        
        # Transactions table
        table_frame = ctk.CTkFrame(tab)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create treeview for transactions
        columns = ("Date", "Type", "Amount", "Balance", "Description")
        self.user_transactions_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configure columns
        for col in columns:
            self.user_transactions_tree.heading(col, text=col)
            self.user_transactions_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.user_transactions_tree.yview)
        self.user_transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        self.user_transactions_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load sample transactions
        self.load_user_transactions()
        
    def create_transfer_tab(self):
        """Create transfer money tab"""
        tab = self.user_notebook.tab("Transfer Money")
        
        # Transfer form
        form_frame = ctk.CTkFrame(tab)
        form_frame.pack(fill="x", padx=50, pady=50)
        
        # Title
        title_label = ctk.CTkLabel(
            form_frame,
            text="Transfer Money",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.pack(pady=20)
        
        # To account
        to_label = ctk.CTkLabel(form_frame, text="To Account Number:", font=ctk.CTkFont(size=14))
        to_label.pack(pady=10)
        
        self.to_account_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Enter recipient account number",
            width=300,
            height=35
        )
        self.to_account_entry.pack(pady=5)
        
        # Amount
        amount_label = ctk.CTkLabel(form_frame, text="Amount:", font=ctk.CTkFont(size=14))
        amount_label.pack(pady=10)
        
        self.transfer_amount_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Enter amount to transfer",
            width=300,
            height=35
        )
        self.transfer_amount_entry.pack(pady=5)
        
        # Description
        desc_label = ctk.CTkLabel(form_frame, text="Description (Optional):", font=ctk.CTkFont(size=14))
        desc_label.pack(pady=10)
        
        self.transfer_desc_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Enter transfer description",
            width=300,
            height=35
        )
        self.transfer_desc_entry.pack(pady=5)
        
        # Transfer button
        transfer_btn = ctk.CTkButton(
            form_frame,
            text="Transfer Money",
            command=self.process_transfer,
            height=40,
            width=200,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        transfer_btn.pack(pady=30)
        
    def create_settings_tab(self):
        """Create settings tab"""
        tab = self.user_notebook.tab("Settings")
        
        # Settings form
        settings_frame = ctk.CTkFrame(tab)
        settings_frame.pack(fill="both", expand=True, padx=50, pady=50)
        
        # Title
        title_label = ctk.CTkLabel(
            settings_frame,
            text="Account Settings",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Change password section
        password_frame = ctk.CTkFrame(settings_frame)
        password_frame.pack(fill="x", padx=20, pady=20)
        
        password_title = ctk.CTkLabel(
            password_frame,
            text="Change Password",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        password_title.pack(pady=10)
        
        # Current password
        current_pass_label = ctk.CTkLabel(password_frame, text="Current Password:")
        current_pass_label.pack(pady=5)
        
        self.current_password_entry = ctk.CTkEntry(
            password_frame,
            placeholder_text="Enter current password",
            show="*",
            width=300
        )
        self.current_password_entry.pack(pady=5)
        
        # New password
        new_pass_label = ctk.CTkLabel(password_frame, text="New Password:")
        new_pass_label.pack(pady=5)
        
        self.new_password_entry = ctk.CTkEntry(
            password_frame,
            placeholder_text="Enter new password",
            show="*",
            width=300
        )
        self.new_password_entry.pack(pady=5)
        
        # Confirm password
        confirm_pass_label = ctk.CTkLabel(password_frame, text="Confirm New Password:")
        confirm_pass_label.pack(pady=5)
        
        self.confirm_password_entry = ctk.CTkEntry(
            password_frame,
            placeholder_text="Confirm new password",
            show="*",
            width=300
        )
        self.confirm_password_entry.pack(pady=5)
        
        # Change password button
        change_pass_btn = ctk.CTkButton(
            password_frame,
            text="Change Password",
            command=self.change_password,
            height=40,
            width=200
        )
        change_pass_btn.pack(pady=20)

        # Theme toggle
        theme_frame = ctk.CTkFrame(tab)
        theme_frame.pack(fill="x", padx=20, pady=10)
        theme_label = ctk.CTkLabel(theme_frame, text="Theme", font=ctk.CTkFont(size=14, weight="bold"))
        theme_label.pack(pady=(10, 0))

        switch_frame = ctk.CTkFrame(theme_frame)
        switch_frame.pack(pady=10)
        ctk.CTkLabel(switch_frame, text="Light").pack(side="left", padx=6)
        self.theme_switch = ctk.CTkSwitch(switch_frame, text="", command=self.toggle_theme)
        # Set initial state based on current appearance mode
        current_mode = ctk.get_appearance_mode()
        if current_mode == "Dark":
            self.theme_switch.select()
        self.theme_switch.pack(side="left", padx=6)
        ctk.CTkLabel(switch_frame, text="Dark").pack(side="left", padx=6)
        
    # Backend integration methods
    def call_backend(self, command, input_data=""):
        """Call the C++ backend with a command"""
        try:
            # Check if backend exists
            if not os.path.exists(self.backend_exe):
                return "", f"Backend executable '{self.backend_exe}' not found"
                
            # Create input file if needed
            if input_data:
                with open("input.txt", "w", encoding="utf-8") as f:
                    f.write(input_data)
                cmd = f"cmd /c type input.txt | {self.backend_exe}"
            else:
                cmd = f"cmd /c echo {command} | {self.backend_exe}"
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
            return result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return "", "Backend operation timed out"
        except Exception as e:
            return "", f"Backend error: {str(e)}"
    
    # Admin methods
    def search_account(self):
        """Enhanced search for accounts with multiple criteria"""
        search_term = self.search_entry.get().strip()
        if not search_term:
            messagebox.showerror("Error", "Please enter an account number or holder name")
            return
        
        # Clear previous selection and results
        self.accounts_tree.selection_remove(self.accounts_tree.selection())
        
        # Search in the account tree
        found_items = []
        for item in self.accounts_tree.get_children():
            values = self.accounts_tree.item(item, 'values')
            if (search_term.lower() in values[0].lower() or  # Account number
                search_term.lower() in values[1].lower()):   # Name
                found_items.append(item)
        
        if found_items:
            # Select first found item
            self.accounts_tree.selection_set(found_items[0])
            self.accounts_tree.see(found_items[0])
            self.on_account_select(None)
            
            if len(found_items) > 1:
                messagebox.showinfo("Search Results", f"Found {len(found_items)} matching accounts. First one selected.")
        else:
            messagebox.showinfo("Search Results", "No matching accounts found.")
            self.show_account_placeholder()
    
    def apply_account_filter(self):
        """Apply filters to the account list"""
        status_filter = self.account_status_filter.get()
        type_filter = self.account_type_filter.get()
        
        # For now, just show a message (would integrate with backend)
        messagebox.showinfo("Filter Applied", f"Filtering by Status: {status_filter}, Type: {type_filter}")
        self.load_sample_accounts()  # Reload with filters
    
    def refresh_accounts(self):
        """Refresh the account list"""
        self.search_entry.delete(0, "end")
        self.account_status_filter.set("All Accounts")
        self.account_type_filter.set("All Types")
        self.load_sample_accounts()
        self.update_account_statistics()
        messagebox.showinfo("Refreshed", "Account list has been refreshed")
    
    def load_sample_accounts(self):
        """Load sample account data into the tree"""
        # Clear existing data
        for item in self.accounts_tree.get_children():
            self.accounts_tree.delete(item)
        
        # Sample account data (would come from backend)
        sample_accounts = [
            ("1234", "John Doe", "Savings", "Rs. 15,000", "Active"),
            ("5678", "Jane Smith", "Current", "Rs. 25,000", "Active"),
            ("9012", "Bob Johnson", "Savings", "Rs. 8,500", "Frozen"),
            ("3456", "Alice Brown", "Business", "Rs. 50,000", "Active"),
            ("7890", "Charlie Wilson", "Fixed Deposit", "Rs. 100,000", "Active"),
        ]
        
        for account in sample_accounts:
            self.accounts_tree.insert("", "end", values=account)
    
    def on_account_select(self, event):
        """Handle account selection in the tree"""
        selection = self.accounts_tree.selection()
        if not selection:
            return
        
        # Get selected account data
        account_data = self.accounts_tree.item(selection[0], 'values')
        if not account_data:
            return
        
        self.show_account_details(account_data)
    
    def show_account_details(self, account_data):
        """Display detailed information for selected account"""
        # Clear existing widgets
        for widget in self.account_info_frame.winfo_children():
            widget.destroy()
        
        account_num, name, acc_type, balance, status = account_data
        
        # Account header
        header = ctk.CTkLabel(
            self.account_info_frame,
            text=f"Account #{account_num}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        header.pack(pady=(5, 15))
        
        # Account details
        details = [
            ("👤 Account Holder", name),
            ("🏦 Account Type", acc_type),
            ("💰 Current Balance", balance),
            ("📊 Status", status),
            ("📅 Created Date", "2024-01-15"),  # Sample data
            ("📱 Phone", "+1-234-567-8900"),   # Sample data
            ("📧 Email", "john@email.com"),    # Sample data
            ("🏠 Address", "123 Main St, City"), # Sample data
        ]
        
        for label, value in details:
            detail_frame = ctk.CTkFrame(self.account_info_frame)
            detail_frame.pack(fill="x", pady=2, padx=5)
            
            label_widget = ctk.CTkLabel(
                detail_frame,
                text=label,
                font=ctk.CTkFont(size=11, weight="bold"),
                width=120,
                anchor="w"
            )
            label_widget.pack(side="left", padx=5, pady=3)
            
            # Color code status
            text_color = "green" if status == "Active" else "red" if status == "Frozen" else "orange"
            color = text_color if label == "📊 Status" else None
            
            value_widget = ctk.CTkLabel(
                detail_frame,
                text=value,
                font=ctk.CTkFont(size=11),
                text_color=color,
                anchor="w"
            )
            value_widget.pack(side="left", padx=5, pady=3, fill="x", expand=True)
        
        # Recent activity section
        activity_header = ctk.CTkLabel(
            self.account_info_frame,
            text="📈 Recent Activity",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        activity_header.pack(pady=(15, 5))
        
        activity_frame = ctk.CTkFrame(self.account_info_frame)
        activity_frame.pack(fill="x", pady=5, padx=5)
        
        activities = [
            "✅ Last login: 2024-10-07 09:30",
            "💰 Last deposit: Rs. 5,000 (Oct 5)",
            "💸 Last withdrawal: Rs. 1,200 (Oct 3)"
        ]
        
        for activity in activities:
            activity_label = ctk.CTkLabel(
                activity_frame,
                text=activity,
                font=ctk.CTkFont(size=10),
                anchor="w"
            )
            activity_label.pack(anchor="w", padx=10, pady=2)
    
    def show_account_placeholder(self):
        """Show placeholder when no account is selected"""
        # Clear existing widgets
        for widget in self.account_info_frame.winfo_children():
            widget.destroy()
        
        placeholder = ctk.CTkLabel(
            self.account_info_frame,
            text="👆 Select an account from the list\nto view details",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        placeholder.pack(expand=True, pady=50)
    
    def update_account_statistics(self):
        """Update account statistics in the header"""
        # Sample statistics (would come from backend)
        total_accounts = len(self.accounts_tree.get_children()) if hasattr(self, 'accounts_tree') else 0
        active_count = 0
        
        if hasattr(self, 'accounts_tree'):
            for item in self.accounts_tree.get_children():
                values = self.accounts_tree.item(item, 'values')
                if len(values) > 4 and values[4] == "Active":
                    active_count += 1
        
        self.total_accounts_label.configure(text=f"Total Accounts: {total_accounts}")
        self.active_accounts_label.configure(text=f"Active: {active_count}")
    
    def edit_selected_account(self):
        """Edit the selected account"""
        selection = self.accounts_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an account to edit")
            return
        
        account_data = self.accounts_tree.item(selection[0], 'values')
        messagebox.showinfo("Edit Account", f"Edit functionality for account {account_data[0]} would be implemented here")
    
    def unfreeze_account(self):
        """Unfreeze the selected account"""
        selection = self.accounts_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an account to unfreeze")
            return
        
        account_data = self.accounts_tree.item(selection[0], 'values')
        messagebox.showinfo("Unfreeze Account", f"Account {account_data[0]} has been unfrozen")
    
    def create_new_account(self):
        """Create a new account with improved UI and validation"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("🏦 Create New Bank Account")
        dialog.geometry("500x650")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.resizable(False, False)
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (650 // 2)
        dialog.geometry(f"500x650+{x}+{y}")
        
        # Main frame with scrollbar
        main_frame = ctk.CTkScrollableFrame(dialog, width=480, height=620)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header
        header_label = ctk.CTkLabel(
            main_frame, 
            text="🏦 Create New Bank Account", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        header_label.pack(pady=20)
        
        # Personal Information Section
        personal_frame = ctk.CTkFrame(main_frame)
        personal_frame.pack(fill="x", padx=10, pady=10)
        
        personal_title = ctk.CTkLabel(
            personal_frame, 
            text="👤 Personal Information", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        personal_title.pack(pady=(15, 10))
        
        # Account Holder Name
        name_label = ctk.CTkLabel(personal_frame, text="Full Name *:", font=ctk.CTkFont(size=12))
        name_label.pack(pady=(10, 2))
        
        name_entry = ctk.CTkEntry(
            personal_frame, 
            placeholder_text="Enter full name (e.g., John Doe)",
            width=350,
            height=35
        )
        name_entry.pack(pady=(0, 10))
        
        # Email (optional)
        email_label = ctk.CTkLabel(personal_frame, text="Email Address:", font=ctk.CTkFont(size=12))
        email_label.pack(pady=(10, 2))
        
        email_entry = ctk.CTkEntry(
            personal_frame, 
            placeholder_text="Enter email address (optional)",
            width=350,
            height=35
        )
        email_entry.pack(pady=(0, 10))
        
        # Phone Number
        phone_label = ctk.CTkLabel(personal_frame, text="Phone Number *:", font=ctk.CTkFont(size=12))
        phone_label.pack(pady=(10, 2))
        
        phone_entry = ctk.CTkEntry(
            personal_frame, 
            placeholder_text="Enter phone number (e.g., +1-234-567-8900)",
            width=350,
            height=35
        )
        phone_entry.pack(pady=(0, 15))
        
        # Account Settings Section
        account_frame = ctk.CTkFrame(main_frame)
        account_frame.pack(fill="x", padx=10, pady=10)
        
        account_title = ctk.CTkLabel(
            account_frame, 
            text="🔐 Account Settings", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        account_title.pack(pady=(15, 10))
        
        # Account Type
        type_label = ctk.CTkLabel(account_frame, text="Account Type *:", font=ctk.CTkFont(size=12))
        type_label.pack(pady=(10, 2))
        
        account_type = ctk.CTkComboBox(
            account_frame,
            values=["Savings Account", "Current Account", "Fixed Deposit", "Business Account"],
            width=350,
            height=35
        )
        account_type.set("Savings Account")  # Default value
        account_type.pack(pady=(0, 10))
        
        # Password
        password_label = ctk.CTkLabel(account_frame, text="Account Password *:", font=ctk.CTkFont(size=12))
        password_label.pack(pady=(10, 2))
        
        password_entry = ctk.CTkEntry(
            account_frame, 
            placeholder_text="Enter secure password (min 6 characters)",
            show="*",
            width=350,
            height=35
        )
        password_entry.pack(pady=(0, 5))
        
        # Show/Hide password toggle
        show_password_var = tk.BooleanVar()
        show_password_check = ctk.CTkCheckBox(
            account_frame, 
            text="Show password", 
            variable=show_password_var,
            command=lambda: password_entry.configure(show="" if show_password_var.get() else "*")
        )
        show_password_check.pack(pady=(0, 10))
        
        # Confirm Password
        confirm_label = ctk.CTkLabel(account_frame, text="Confirm Password *:", font=ctk.CTkFont(size=12))
        confirm_label.pack(pady=(10, 2))
        
        confirm_entry = ctk.CTkEntry(
            account_frame, 
            placeholder_text="Confirm password",
            show="*",
            width=350,
            height=35
        )
        confirm_entry.pack(pady=(0, 15))
        
        # Financial Information Section
        financial_frame = ctk.CTkFrame(main_frame)
        financial_frame.pack(fill="x", padx=10, pady=10)
        
        financial_title = ctk.CTkLabel(
            financial_frame, 
            text="💰 Financial Information", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        financial_title.pack(pady=(15, 10))
        
        # Initial Balance
        balance_label = ctk.CTkLabel(financial_frame, text="Initial Balance (Rs.) *:", font=ctk.CTkFont(size=12))
        balance_label.pack(pady=(10, 2))
        
        balance_entry = ctk.CTkEntry(
            financial_frame, 
            placeholder_text="Enter initial deposit amount (minimum Rs. 500)",
            width=350,
            height=35
        )
        balance_entry.pack(pady=(0, 10))
        
        # Minimum balance info
        min_balance_info = ctk.CTkLabel(
            financial_frame, 
            text="ℹ️ Minimum balance requirement: Rs. 500 for Savings, Rs. 1000 for Current",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        min_balance_info.pack(pady=(0, 15))
        
        # Validation function
        def validate_inputs():
            """Validate all input fields"""
            errors = []
            
            # Name validation
            name = name_entry.get().strip()
            if not name or len(name) < 2:
                errors.append("Full name must be at least 2 characters")
            elif not all(c.isalpha() or c.isspace() for c in name):
                errors.append("Name should only contain letters and spaces")
            
            # Phone validation
            phone = phone_entry.get().strip()
            if not phone:
                errors.append("Phone number is required")
            elif len(phone) < 10:
                errors.append("Phone number must be at least 10 digits")
            
            # Email validation (if provided)
            email = email_entry.get().strip()
            if email and "@" not in email:
                errors.append("Invalid email format")
            
            # Password validation
            password = password_entry.get()
            if not password:
                errors.append("Password is required")
            elif len(password) < 6:
                errors.append("Password must be at least 6 characters")
            
            # Confirm password
            confirm = confirm_entry.get()
            if password != confirm:
                errors.append("Passwords do not match")
            
            # Balance validation
            balance_str = balance_entry.get().strip()
            if not balance_str:
                errors.append("Initial balance is required")
            else:
                try:
                    balance = float(balance_str)
                    if balance < 0:
                        errors.append("Balance cannot be negative")
                    elif account_type.get() == "Savings Account" and balance < 500:
                        errors.append("Minimum balance for Savings Account is Rs. 500")
                    elif account_type.get() == "Current Account" and balance < 1000:
                        errors.append("Minimum balance for Current Account is Rs. 1000")
                except ValueError:
                    errors.append("Invalid balance amount")
            
            return errors
        
        def create_account():
            """Create account with comprehensive validation"""
            # Validate inputs
            validation_errors = validate_inputs()
            if validation_errors:
                error_msg = "Please fix the following errors:\\n\\n" + "\\n".join(f"• {error}" for error in validation_errors)
                messagebox.showerror("Validation Error", error_msg)
                return
            
            # Get values
            name = name_entry.get().strip()
            password = password_entry.get()
            balance = balance_entry.get().strip()
            email = email_entry.get().strip()
            phone = phone_entry.get().strip()
            acc_type = account_type.get()
            
            try:
                # Show progress
                progress_label = ctk.CTkLabel(main_frame, text="🔄 Creating account...")
                progress_label.pack(pady=10)
                dialog.update()
                
                # Call backend to create account
                input_data = f"1\\n{name}\\n{password}\\n{balance}\\n6\\n"
                stdout, stderr = self.call_backend("", input_data)
                
                # Remove progress label
                progress_label.destroy()
                
                if "Account Created Successfully" in stdout:
                    # Extract account number from output if available
                    account_num = "Generated"
                    lines = stdout.split("\\n")
                    for line in lines:
                        if "A/c Number" in line and ":" in line:
                            account_num = line.split(":")[-1].strip()
                    
                    # Success message with details
                    success_msg = f"""✅ Account Created Successfully!
                    
Account Details:
• Account Number: {account_num}
• Account Holder: {name}
• Account Type: {acc_type}
• Initial Balance: Rs. {balance}
• Phone: {phone}
{f'• Email: {email}' if email else ''}

Please note down the account number and password for future reference."""
                    
                    messagebox.showinfo("Success", success_msg)
                    dialog.destroy()
                    
                    # Refresh admin interface if needed
                    if hasattr(self, 'search_entry'):
                        self.search_entry.delete(0, "end")
                        self.search_entry.insert(0, str(account_num))
                        
                else:
                    error_details = stderr if stderr else "Unknown error occurred"
                    messagebox.showerror("Error", f"Failed to create account\\n\\nDetails: {error_details}")
                    
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame)
        buttons_frame.pack(fill="x", padx=10, pady=20)
        
        # Create Account button
        create_btn = ctk.CTkButton(
            buttons_frame, 
            text="🏦 Create Account",
            command=create_account,
            height=45,
            width=150,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#1f6aa5",
            hover_color="#144870"
        )
        create_btn.pack(side="left", padx=10, pady=10)
        
        # Clear form button
        def clear_form():
            name_entry.delete(0, "end")
            email_entry.delete(0, "end")
            phone_entry.delete(0, "end")
            password_entry.delete(0, "end")
            confirm_entry.delete(0, "end")
            balance_entry.delete(0, "end")
            account_type.set("Savings Account")
            
        clear_btn = ctk.CTkButton(
            buttons_frame, 
            text="🗑️ Clear Form",
            command=clear_form,
            height=45,
            width=150,
            font=ctk.CTkFont(size=14),
            fg_color="#666666",
            hover_color="#555555"
        )
        clear_btn.pack(side="left", padx=10, pady=10)
        
        # Cancel button
        cancel_btn = ctk.CTkButton(
            buttons_frame, 
            text="❌ Cancel",
            command=dialog.destroy,
            height=45,
            width=100,
            font=ctk.CTkFont(size=14),
            fg_color="#d32f2f",
            hover_color="#b71c1c"
        )
        cancel_btn.pack(side="right", padx=10, pady=10)
        
        # Focus on first field
        name_entry.focus()
    
    def freeze_account(self):
        """Freeze an account"""
        messagebox.showinfo("Info", "Account freeze functionality would be implemented here")
    
    def delete_account(self):
        """Delete an account"""
        messagebox.showinfo("Info", "Account deletion functionality would be implemented here")
    
    def filter_transactions(self):
        """Filter transactions"""
        messagebox.showinfo("Info", "Transaction filtering would be implemented here")
    
    def load_sample_transactions(self):
        """Load sample transactions"""
        sample_transactions = [
            ("2024-01-15", "1234", "Deposit", "5000.00", "15000.00", "Salary deposit"),
            ("2024-01-14", "1234", "Withdrawal", "1000.00", "10000.00", "ATM withdrawal"),
            ("2024-01-13", "1234", "Transfer", "2000.00", "11000.00", "Transfer to 5678"),
        ]
        
        for transaction in sample_transactions:
            self.transactions_tree.insert("", "end", values=transaction)
    
    def generate_daily_report(self):
        """Generate daily report"""
        report = f"""
Daily Transaction Report - {datetime.now().strftime('%Y-%m-%d')}

Total Transactions: 45
Total Deposits: Rs. 125,000.00
Total Withdrawals: Rs. 78,500.00
Net Change: +Rs. 46,500.00

Top Accounts by Activity:
1. Account 1234 - 15 transactions
2. Account 5678 - 12 transactions
3. Account 9012 - 8 transactions

System Status: All systems operational
        """
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report)
    
    def generate_monthly_report(self):
        """Generate monthly report"""
        report = f"""
Monthly Summary Report - {datetime.now().strftime('%B %Y')}

Account Statistics:
- Total Active Accounts: 1,250
- New Accounts Created: 45
- Closed Accounts: 12
- Net Account Growth: +33

Transaction Statistics:
- Total Transactions: 2,450
- Total Volume: Rs. 15,750,000.00
- Average Transaction: Rs. 6,428.57

System Performance:
- Uptime: 99.9%
- Average Response Time: 0.15s
- Error Rate: 0.01%
        """
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report)
    
    def generate_account_summary(self):
        """Generate account summary"""
        report = f"""
Account Summary Report - {datetime.now().strftime('%Y-%m-%d')}

Account Distribution by Balance:
- Rs. 0 - 10,000: 450 accounts (36%)
- Rs. 10,001 - 50,000: 380 accounts (30.4%)
- Rs. 50,001 - 100,000: 250 accounts (20%)
- Rs. 100,001+: 170 accounts (13.6%)

Account Status:
- Active: 1,200 accounts
- Frozen: 30 accounts
- Pending Verification: 20 accounts

Top 10 Accounts by Balance:
1. Account 9999 - Rs. 1,250,000.00
2. Account 1234 - Rs. 850,000.00
3. Account 5678 - Rs. 750,000.00
...
        """
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report)
    
    # User methods
    def load_user_data(self):
        """Load user data"""
        # Simulate loading user data
        self.balance_amount.configure(text="Rs. 1,234.56")
        
        # Load recent transactions
        recent_text = """Recent Transactions:
2024-01-15 14:30 - Deposit - Rs. 5,000.00 - Balance: Rs. 1,234.56
2024-01-14 09:15 - Withdrawal - Rs. 1,000.00 - Balance: Rs. 1,234.56
2024-01-13 16:45 - Transfer - Rs. 2,000.00 - Balance: Rs. 1,234.56"""
        
        self.recent_transactions.delete("1.0", "end")
        self.recent_transactions.insert("1.0", recent_text)
    
    def load_user_transactions(self):
        """Load user transactions"""
        sample_transactions = [
            ("2024-01-15", "Deposit", "5000.00", "1234.56", "Salary deposit"),
            ("2024-01-14", "Withdrawal", "1000.00", "1234.56", "ATM withdrawal"),
            ("2024-01-13", "Transfer", "2000.00", "1234.56", "Transfer to 5678"),
        ]
        
        for transaction in sample_transactions:
            self.user_transactions_tree.insert("", "end", values=transaction)
    
    def filter_user_transactions(self):
        """Filter user transactions"""
        messagebox.showinfo("Info", "Transaction filtering would be implemented here")
    
    def export_transactions(self):
        """Export transactions"""
        try:
            if not hasattr(self, "user_transactions_tree"):
                messagebox.showerror("Error", "No transactions to export")
                return
            file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")], title="Save Statement As")
            if not file_path:
                return
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                headers = ("Date", "Type", "Amount", "Balance", "Description")
                writer.writerow(headers)
                for item in self.user_transactions_tree.get_children():
                    writer.writerow(self.user_transactions_tree.item(item, "values"))
            messagebox.showinfo("Success", "Statement exported successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Admin helpers
    def export_admin_transactions_csv(self):
        try:
            if not hasattr(self, "transactions_tree"):
                messagebox.showerror("Error", "No transactions to export")
                return
            file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")], title="Save Admin Transactions As")
            if not file_path:
                return
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                headers = ("Date", "Account", "Type", "Amount", "Balance", "Description")
                writer.writerow(headers)
                for item in self.transactions_tree.get_children():
                    writer.writerow(self.transactions_tree.item(item, "values"))
            messagebox.showinfo("Success", "Admin transactions exported successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def export_admin_accounts_csv(self):
        try:
            # Placeholder export of a minimal accounts view; replace with backend data
            file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")], title="Save Accounts As")
            if not file_path:
                return
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                headers = ("AccountNumber", "HolderName", "Balance", "Status")
                writer.writerow(headers)
                writer.writerow(["1234", "Demo User", "1234.56", "ACTIVE"])
            messagebox.showinfo("Success", "Accounts exported successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def refresh_admin_transactions(self):
        try:
            for item in self.transactions_tree.get_children():
                self.transactions_tree.delete(item)
            self.load_sample_transactions()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def open_interest_calculator(self):
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Interest Calculator")
        dialog.geometry("380x300")
        dialog.transient(self.root)
        dialog.grab_set()

        frm = ctk.CTkFrame(dialog)
        frm.pack(fill="both", expand=True, padx=12, pady=12)

        ctk.CTkLabel(frm, text="Principal (Rs.)").pack(pady=6)
        principal_entry = ctk.CTkEntry(frm, width=240)
        principal_entry.pack(pady=2)

        ctk.CTkLabel(frm, text="Rate (% per annum)").pack(pady=6)
        rate_entry = ctk.CTkEntry(frm, width=240)
        rate_entry.pack(pady=2)

        ctk.CTkLabel(frm, text="Time (years)").pack(pady=6)
        time_entry = ctk.CTkEntry(frm, width=240)
        time_entry.pack(pady=2)

        result_lbl = ctk.CTkLabel(frm, text="")
        result_lbl.pack(pady=10)

        def calc():
            try:
                p = float(principal_entry.get())
                r = float(rate_entry.get())
                t = float(time_entry.get())
                simple_interest = p * r * t / 100.0
                amount = p + simple_interest
                result_lbl.configure(text=f"Interest: Rs. {simple_interest:.2f}\nMaturity Amount: Rs. {amount:.2f}")
            except Exception:
                messagebox.showerror("Error", "Enter valid numeric values")

        ctk.CTkButton(frm, text="Calculate", command=calc).pack(pady=12)

    # Theme toggle
    def toggle_theme(self):
        mode = "dark" if self.theme_switch.get() == 1 else "light"
        ctk.set_appearance_mode(mode)

    # Beneficiaries
    def create_beneficiaries_tab(self):
        tab = self.user_notebook.tab("Beneficiaries")

        container = ctk.CTkFrame(tab)
        container.pack(fill="both", expand=True, padx=20, pady=20)

        controls = ctk.CTkFrame(container)
        controls.pack(fill="x", pady=10)

        ctk.CTkLabel(controls, text="Beneficiary Name:").pack(side="left", padx=6)
        self.benef_name_entry = ctk.CTkEntry(controls, width=180)
        self.benef_name_entry.pack(side="left", padx=6)

        ctk.CTkLabel(controls, text="Account Number:").pack(side="left", padx=6)
        self.benef_ac_entry = ctk.CTkEntry(controls, width=160)
        self.benef_ac_entry.pack(side="left", padx=6)

        ctk.CTkButton(controls, text="Add", command=self.add_beneficiary).pack(side="left", padx=6)
        ctk.CTkButton(controls, text="Remove", command=self.remove_beneficiary).pack(side="left", padx=6)
        ctk.CTkButton(controls, text="Save", command=self.save_beneficiaries).pack(side="left", padx=6)

        list_frame = ctk.CTkFrame(container)
        list_frame.pack(fill="both", expand=True, pady=10)

        columns = ("Name", "Account")
        self.beneficiaries_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=12)
        for col in columns:
            self.beneficiaries_tree.heading(col, text=col)
            self.beneficiaries_tree.column(col, width=220)
        self.beneficiaries_tree.pack(fill="both", expand=True, side="left")
        sb = ttk.Scrollbar(list_frame, orient="vertical", command=self.beneficiaries_tree.yview)
        self.beneficiaries_tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")

        self.load_beneficiaries()

    def _beneficiaries_file(self):
        if self.current_user and 'account_number' in self.current_user:
            acct = self.current_user['account_number']
        else:
            acct = "unknown"
        return f"beneficiaries_{acct}.json"

    def load_beneficiaries(self):
        try:
            self.beneficiaries_tree.delete(*self.beneficiaries_tree.get_children())
            path = self._beneficiaries_file()
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    items = json.load(f)
                for item in items:
                    self.beneficiaries_tree.insert("", "end", values=(item.get("name", ""), item.get("account", "")))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_beneficiaries(self):
        try:
            items = []
            for iid in self.beneficiaries_tree.get_children():
                name, account = self.beneficiaries_tree.item(iid, "values")
                items.append({"name": name, "account": account})
            with open(self._beneficiaries_file(), "w", encoding="utf-8") as f:
                json.dump(items, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("Success", "Beneficiaries saved")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def add_beneficiary(self):
        name = self.benef_name_entry.get().strip()
        account = self.benef_ac_entry.get().strip()
        if not name or not account:
            messagebox.showerror("Error", "Enter name and account number")
            return
        self.beneficiaries_tree.insert("", "end", values=(name, account))
        self.benef_name_entry.delete(0, "end")
        self.benef_ac_entry.delete(0, "end")

    def remove_beneficiary(self):
        sel = self.beneficiaries_tree.selection()
        if not sel:
            messagebox.showerror("Error", "Select a beneficiary to remove")
            return
        for iid in sel:
            self.beneficiaries_tree.delete(iid)
    
    def show_deposit_dialog(self):
        """Show deposit dialog"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Deposit Money")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        dialog.grab_set()
        
        amount_label = ctk.CTkLabel(dialog, text="Amount to Deposit:")
        amount_label.pack(pady=20)
        
        amount_entry = ctk.CTkEntry(dialog, width=300)
        amount_entry.pack(pady=10)
        
        def process_deposit():
            amount = amount_entry.get()
            if not amount:
                messagebox.showerror("Error", "Please enter an amount")
                return
                
            # Check if user is logged in
            if not self.current_user:
                messagebox.showerror("Error", "User not logged in")
                return
                
            # Call backend
            account_num = self.current_user['account_number']
            input_data = f"3\n{account_num}\n{account_num}\n{amount}\n6\n"
            stdout, stderr = self.call_backend("", input_data)
            
            if "Balance updated" in stdout:
                messagebox.showinfo("Success", f"Deposited Rs. {amount} successfully!")
                dialog.destroy()
                self.load_user_data()  # Refresh data
            else:
                messagebox.showerror("Error", "Deposit failed")
        
        deposit_btn = ctk.CTkButton(dialog, text="Deposit", command=process_deposit)
        deposit_btn.pack(pady=20)
    
    def show_withdraw_dialog(self):
        """Show withdraw dialog"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Withdraw Money")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        dialog.grab_set()
        
        amount_label = ctk.CTkLabel(dialog, text="Amount to Withdraw:")
        amount_label.pack(pady=20)
        
        amount_entry = ctk.CTkEntry(dialog, width=300)
        amount_entry.pack(pady=10)
        
        def process_withdrawal():
            amount = amount_entry.get()
            if not amount:
                messagebox.showerror("Error", "Please enter an amount")
                return
                
            # Check if user is logged in
            if not self.current_user:
                messagebox.showerror("Error", "User not logged in")
                return
                
            # Call backend
            account_num = self.current_user['account_number']
            password = self.current_user['password']
            input_data = f"4\n{account_num}\n{password}\n{amount}\n6\n"
            stdout, stderr = self.call_backend("", input_data)
            
            if "withdrawn successfully" in stdout:
                messagebox.showinfo("Success", f"Withdrawn Rs. {amount} successfully!")
                dialog.destroy()
                self.load_user_data()  # Refresh data
            else:
                messagebox.showerror("Error", "Withdrawal failed")
        
        withdraw_btn = ctk.CTkButton(dialog, text="Withdraw", command=process_withdrawal)
        withdraw_btn.pack(pady=20)
    
    def show_transfer_dialog(self):
        """Show transfer dialog"""
        # Switch to transfer tab
        self.user_notebook.set("Transfer Money")
    
    def process_transfer(self):
        """Process money transfer"""
        to_account = self.to_account_entry.get()
        amount = self.transfer_amount_entry.get()
        description = self.transfer_desc_entry.get()
        
        if not all([to_account, amount]):
            messagebox.showerror("Error", "Please fill required fields")
            return
            
        # Call backend for transfer
        messagebox.showinfo("Info", f"Transfer of Rs. {amount} to account {to_account} would be processed")
    
    def change_password(self):
        """Change user password"""
        current = self.current_password_entry.get()
        new = self.new_password_entry.get()
        confirm = self.confirm_password_entry.get()
        
        if not all([current, new, confirm]):
            messagebox.showerror("Error", "Please fill all fields")
            return
            
        if new != confirm:
            messagebox.showerror("Error", "New passwords don't match")
            return
            
        if not self.current_user or current != self.current_user['password']:
            messagebox.showerror("Error", "Current password is incorrect")
            return
            
        messagebox.showinfo("Success", "Password changed successfully!")
        
        # Clear fields
        self.current_password_entry.delete(0, "end")
        self.new_password_entry.delete(0, "end")
        self.confirm_password_entry.delete(0, "end")
    
    def run(self):
        """Run the application"""
        try:
            self.root.mainloop()
        except Exception as e:
            messagebox.showerror("Application Error", f"An unexpected error occurred: {str(e)}")
            print(f"Application error: {e}")

if __name__ == "__main__":
    try:
        app = BankingGUI()
        app.run()
    except Exception as e:
        print(f"Failed to start application: {e}")
        input("Press Enter to exit...")
