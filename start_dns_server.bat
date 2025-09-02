title Secure DNS Server - Threat Blocking

@echo off
REM --- Ask for Admin Privileges ---
:: This will re-run this script as administrator if it's not already
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Requesting admin privileges...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

REM --- Navigate to the project directory ---
cd /d "C:\Users\ASUS\Desktop\SecureDNS\dns_server"

REM --- Start the DNS Server ---
echo [*] Launching Secure DNS Server...
python server.py

pause
