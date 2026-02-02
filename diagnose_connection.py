"""
Diagnostic script to troubleshoot webhook connection issues
Checks: Local bot, Port Forwarding, Firewall, Public IP, DNS
"""
import socket
import subprocess
import requests
import json
from datetime import datetime

def print_header(text):
    """In header"""
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def check_local_bot(local_url="http://localhost:80/alert"):
    """Check if bot running locally"""
    print_header("1️⃣  CHECK LOCAL BOT (localhost:80)")
    
    try:
        response = requests.get(local_url.replace('/alert', ''), timeout=5)
        print(f"✅ Bot is RUNNING locally")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        return True
    except requests.exceptions.ConnectionError:
        print(f"❌ Bot is NOT running on localhost:80")
        print(f"   Fix: Run 'python main.py' in another terminal\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def check_local_ip():
    """Kiểm tra Local IP"""
    print_header("2️⃣  CHECK LOCAL IP ADDRESS")
    
    try:
        # Get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        
        print(f"✅ Local IP: {local_ip}\n")
        return local_ip
    except Exception as e:
        print(f"❌ Error getting local IP: {str(e)}\n")
        return None

def check_public_ip():
    """Kiểm tra Public IP"""
    print_header("3️⃣  CHECK PUBLIC IP ADDRESS")
    
    try:
        response = requests.get("https://api.ipify.org?format=json", timeout=5)
        public_ip = response.json()['ip']
        print(f"✅ Public IP: {public_ip}\n")
        return public_ip
    except Exception as e:
        print(f"❌ Error getting public IP: {str(e)}\n")
        print(f"   Try: https://www.whatismyipaddress.com/\n")
        return None

def check_port_forwarding(public_ip, port=80):
    """Kiểm tra Port Forwarding"""
    print_header("4️⃣  CHECK PORT FORWARDING")
    
    print(f"Testing if port {port} is open on {public_ip}...\n")
    
    try:
        # Phương pháp 1: Socket connection
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        result = sock.connect_ex((public_ip, port))
        sock.close()
        
        if result == 0:
            print(f"✅ Port {port} is OPEN on {public_ip}")
            print(f"   Port Forwarding is configured correctly\n")
            return True
        else:
            print(f"❌ Port {port} is CLOSED on {public_ip}")
            print(f"   Port Forwarding is NOT configured\n")
            print(f"   Fix:")
            print(f"   1. Log in to Router (http://192.168.1.1)")
            print(f"   2. Go to: Advanced → Port Forwarding")
            print(f"   3. Set:")
            print(f"      External Port: 80")
            print(f"      Internal Port: 80")
            print(f"      Internal IP: {socket.gethostbyname(socket.gethostname())}")
            print(f"      Protocol: TCP")
            print(f"   4. Save and reboot router\n")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def check_firewall():
    """Kiểm tra Windows Firewall"""
    print_header("5️⃣  CHECK WINDOWS FIREWALL")
    
    print("Checking if Python is allowed through firewall...\n")
    
    try:
        # Kiểm tra quy tắc firewall
        result = subprocess.run(
            ["powershell", "-Command", 
             "Get-NetFirewallRule -DisplayName '*Trading*' -ErrorAction SilentlyContinue"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if "Trading" in result.stdout:
            print(f"✅ Firewall rule found: 'Trading Bot Port 80'\n")
            return True
        else:
            print(f"⚠️  No firewall rule found for Trading Bot")
            print(f"   Fix: Run in PowerShell (Admin):\n")
            print(f"   New-NetFirewallRule -DisplayName 'Trading Bot Port 80' `")
            print(f"     -Direction Inbound -LocalPort 80 -Protocol TCP -Action Allow\n")
            return False
            
    except Exception as e:
        print(f"⚠️  Could not check firewall: {str(e)}\n")
        return False

def check_webhook_url(webhook_url):
    """Kiểm tra webhook URL công khai"""
    print_header("6️⃣  CHECK PUBLIC WEBHOOK URL")
    
    print(f"Testing: {webhook_url}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json={"action": "TEST"},
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"✅ Webhook URL is ACCESSIBLE")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to {webhook_url}")
        print(f"   This means Port Forwarding is not working\n")
        return False
    except requests.exceptions.Timeout:
        print(f"❌ Connection timeout to {webhook_url}")
        print(f"   Check if port is really open\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def full_diagnostic(webhook_url):
    """Chạy đầy đủ diagnostic"""
    print_header("🔍 WEBHOOK CONNECTION DIAGNOSTIC")
    print(f"Webhook URL: {webhook_url}\n")
    
    results = {}
    
    # 1. Check local bot
    results['local_bot'] = check_local_bot()
    
    if not results['local_bot']:
        print("\n⚠️  Bot is not running locally. Start it first with: python main.py\n")
        return results
    
    # 2. Get local IP
    local_ip = check_local_ip()
    
    # 3. Get public IP
    public_ip = check_public_ip()
    
    # 4. Check port forwarding
    if public_ip:
        results['port_forwarding'] = check_port_forwarding(public_ip)
    else:
        results['port_forwarding'] = False
    
    # 5. Check firewall
    results['firewall'] = check_firewall()
    
    # 6. Check webhook URL
    results['webhook_url'] = check_webhook_url(webhook_url)
    
    # Summary
    print_header("📋 DIAGNOSTIC SUMMARY")
    
    checks = {
        'local_bot': '✅ Bot running locally',
        'port_forwarding': '✅ Port 80 open (Port Forwarding)',
        'firewall': '✅ Firewall allows connection',
        'webhook_url': '✅ Public webhook URL works'
    }
    
    for check, desc in checks.items():
        if check in results:
            status = "✅" if results[check] else "❌"
            print(f"{status} {desc}: {'PASS' if results[check] else 'FAIL'}")
    
    # Recommendations
    print("\n" + "="*70)
    print("  TROUBLESHOOTING CHECKLIST")
    print("="*70 + "\n")
    
    if not results.get('local_bot'):
        print("❌ Step 1: Start the bot")
        print("   Command: python main.py\n")
    
    if not results.get('port_forwarding'):
        print("❌ Step 2: Configure Port Forwarding")
        print("   1. Login to router: http://192.168.1.1 (or 192.168.0.1)")
        print("   2. Find: Advanced → Port Forwarding")
        print("   3. Create rule:")
        print(f"      - External Port: 80")
        print(f"      - Internal Port: 80")
        print(f"      - Internal IP: {local_ip or '192.168.x.x'}")
        print(f"      - Protocol: TCP")
        print("   4. Save and restart router\n")
    
    if not results.get('firewall'):
        print("❌ Step 3: Allow Python through Firewall")
        print("   Run in PowerShell (Admin):")
        print("   New-NetFirewallRule -DisplayName 'Trading Bot Port 80' \\")
        print("     -Direction Inbound -LocalPort 80 -Protocol TCP -Action Allow\n")
    
    if results.get('local_bot') and results.get('port_forwarding'):
        print("✅ All systems go! Port Forwarding is working correctly")
        print("   You can now:")
        print("   1. Use webhook URL in TradingView alerts")
        print("   2. Test with: python test_webhook_alert.py\n")
    
    print("="*70 + "\n")
    
    return results

if __name__ == "__main__":
    import sys
    
    # Get webhook URL from args or use default
    if len(sys.argv) > 1:
        webhook_url = sys.argv[1]
    else:
        webhook_url = "http://42.116.163.188:80/alert"
    
    full_diagnostic(webhook_url)
