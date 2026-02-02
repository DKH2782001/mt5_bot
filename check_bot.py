"""
Script to check if Trading Bot is running
Shows various ways to verify bot status
"""
import requests
import socket
import subprocess
import time
from datetime import datetime

def print_header(text):
    """In header"""
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def check_localhost_connection(port=80):
    """Method 1: Check localhost:80"""
    print_header("METHOD 1: Check localhost:80 (Local Connection)")
    
    url = f"http://localhost:{port}"
    
    print(f"Testing: {url}\n")
    
    try:
        response = requests.get(url, timeout=3)
        print(f"✅ BOT IS RUNNING")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        return True
    except requests.exceptions.ConnectionError:
        print(f"❌ BOT IS NOT RUNNING")
        print(f"   Connection refused on localhost:{port}\n")
        return False
    except Exception as e:
        print(f"⚠️  Error: {str(e)}\n")
        return False

def check_port_listening(port=80):
    """Method 2: Check if port is listening"""
    print_header("METHOD 2: Check if Port 80 is Listening")
    
    print(f"Checking if port {port} is listening...\n")
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            print(f"✅ BOT IS RUNNING")
            print(f"   Port {port} is listening\n")
            return True
        else:
            print(f"❌ BOT IS NOT RUNNING")
            print(f"   Port {port} is NOT listening\n")
            return False
    except Exception as e:
        print(f"⚠️  Error: {str(e)}\n")
        return False

def check_process_running():
    """Method 3: Check Python process"""
    print_header("METHOD 3: Check Python Process")
    
    print("Searching for 'python main.py' process...\n")
    
    try:
        result = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq python.exe"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if "python.exe" in result.stdout:
            print(f"✅ PYTHON IS RUNNING")
            print(f"\nRunning Python processes:")
            print(result.stdout)
            return True
        else:
            print(f"❌ PYTHON IS NOT RUNNING\n")
            return False
    except Exception as e:
        print(f"⚠️  Error: {str(e)}\n")
        return False

def check_api_endpoints(port=80):
    """Method 4: Check API endpoints"""
    print_header("METHOD 4: Check API Endpoints")
    
    endpoints = [
        "/status",
        "/health",
        "/positions",
        "/history"
    ]
    
    base_url = f"http://localhost:{port}"
    print(f"Testing endpoints on {base_url}...\n")
    
    results = {}
    for endpoint in endpoints:
        url = f"{base_url}{endpoint}"
        try:
            response = requests.get(url, timeout=3)
            status = "✅" if response.status_code == 200 else "⚠️"
            print(f"{status} {endpoint:15} → {response.status_code}")
            results[endpoint] = response.status_code == 200
        except:
            print(f"❌ {endpoint:15} → Connection failed")
            results[endpoint] = False
    
    all_working = all(results.values())
    print()
    
    if all_working:
        print("✅ ALL ENDPOINTS WORKING - BOT IS FULLY OPERATIONAL\n")
        return True
    elif any(results.values()):
        print("⚠️  SOME ENDPOINTS WORKING - BOT IS PARTIALLY RUNNING\n")
        return True
    else:
        print("❌ NO ENDPOINTS RESPONDING - BOT IS NOT RUNNING\n")
        return False

def check_bot_status(port=80):
    """Method 5: Get detailed bot status"""
    print_header("METHOD 5: Get Bot Status & Details")
    
    url = f"http://localhost:{port}/status"
    print(f"Getting status from: {url}\n")
    
    try:
        response = requests.get(url, timeout=3)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ BOT IS RUNNING\n")
            print("Bot Status:")
            for key, value in data.items():
                if key != 'account':
                    print(f"  {key}: {value}")
            
            if 'account' in data and data['account']:
                print(f"\nAccount Info:")
                for key, value in data['account'].items():
                    print(f"  {key}: {value}")
            print()
            return True
        else:
            print(f"❌ Error: {response.status_code}\n")
            return False
    except Exception as e:
        print(f"❌ BOT IS NOT RUNNING")
        print(f"   Error: {str(e)}\n")
        return False

def check_windows_firewall():
    """Method 6: Check Windows Firewall rules"""
    print_header("METHOD 6: Check Windows Firewall Rules")
    
    print("Checking if Python is allowed through firewall...\n")
    
    try:
        result = subprocess.run(
            ["powershell", "-Command", 
             "Get-NetFirewallProfile -Profile Public | Select-Object -Property Name, Enabled"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        print("Firewall Status:")
        print(result.stdout)
        return True
    except Exception as e:
        print(f"⚠️  Could not check firewall: {str(e)}\n")
        return False

def quick_check(port=80):
    """Quick check - only method 1 & 2"""
    print_header("⚡ QUICK CHECK - IS BOT RUNNING?")
    
    # Try localhost
    try:
        response = requests.get(f"http://localhost:{port}", timeout=2)
        print(f"✅ YES - Bot is RUNNING")
        print(f"   URL: http://localhost:{port}")
        print(f"   Status: {response.status_code}\n")
        return True
    except:
        pass
    
    # Try port listening
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            print(f"✅ YES - Bot is RUNNING")
            print(f"   Port {port} is listening\n")
            return True
    except:
        pass
    
    # If both failed
    print(f"❌ NO - Bot is NOT RUNNING")
    print(f"   Start bot with: python main.py\n")
    return False

def full_diagnostic(port=80):
    """Run all checks"""
    print_header("🔍 FULL BOT STATUS DIAGNOSTIC")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    checks = [
        ("Localhost Connection", lambda: check_localhost_connection(port)),
        ("Port Listening", lambda: check_port_listening(port)),
        ("Python Process", lambda: check_process_running()),
        ("API Endpoints", lambda: check_api_endpoints(port)),
        ("Bot Status Details", lambda: check_bot_status(port)),
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except:
            results[name] = False
    
    # Summary
    print_header("📋 SUMMARY")
    for name, result in results.items():
        status = "✅" if result else "❌"
        print(f"{status} {name}")
    
    all_good = results.get("Bot Status Details", False)
    print()
    
    if all_good:
        print("✅ BOT IS FULLY OPERATIONAL\n")
    else:
        print("❌ BOT IS NOT RUNNING\n")
        print("To start the bot:")
        print("  1. Open PowerShell or Command Prompt")
        print("  2. Navigate to bot folder: cd c:\\Users\\pc\\Desktop\\CODE\\mt5_bot")
        print("  3. Run: python main.py")
        print("  4. Wait for message: 'Server running on http://0.0.0.0:80'\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "full":
        full_diagnostic()
    else:
        quick_check()
        print("\nFor detailed diagnostic, run: python check_bot.py full")
