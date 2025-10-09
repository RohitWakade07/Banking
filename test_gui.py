"""
Test script to verify the banking GUI works correctly
"""
import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        import customtkinter as ctk
        import tkinter as tk
        from tkinter import messagebox, ttk, filedialog
        import csv
        import subprocess
        import json
        import threading
        from datetime import datetime
        print("✅ All required modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_backend_exists():
    """Test if backend executable exists"""
    backend_exe = "banking.exe"
    if os.path.exists(backend_exe):
        print("✅ Backend executable found")
        return True
    else:
        print("❌ Backend executable not found")
        return False

def test_gui_initialization():
    """Test if GUI can be initialized without errors"""
    try:
        # Import the BankingGUI class
        sys.path.insert(0, os.getcwd())
        from banking_gui import BankingGUI
        
        # Create instance (but don't run mainloop)
        app = BankingGUI()
        print("✅ GUI initialized successfully")
        
        # Test some basic functionality
        app.current_user = {"account_number": 1234, "password": "test"}
        benefits_file = app._beneficiaries_file()
        print(f"✅ Beneficiaries file path: {benefits_file}")
        
        return True
    except Exception as e:
        print(f"❌ GUI initialization error: {e}")
        return False

if __name__ == "__main__":
    print("Banking GUI Test Suite")
    print("=" * 30)
    
    tests_passed = 0
    total_tests = 3
    
    if test_imports():
        tests_passed += 1
        
    if test_backend_exists():
        tests_passed += 1
        
    if test_gui_initialization():
        tests_passed += 1
    
    print("=" * 30)
    print(f"Tests passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The GUI should work correctly.")
    else:
        print("⚠️  Some tests failed. Check the issues above.")