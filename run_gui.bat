@echo off
echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Starting Banking Management System GUI...
python banking_gui.py

pause

