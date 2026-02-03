"""
Script kiểm tra kết nối Webhook từ TradingView
Giúp test và debug alert trước khi chạy bot thực tế
"""
import requests
import json
from datetime import datetime
import time


def print_header(text):
    """In header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def test_webhook_connection(webhook_url):
    """Test kết nối webhook"""
    print_header("🌐 WEBHOOK CONNECTION TEST")
    try:
        response = requests.get(webhook_url.replace('/alert', ''), timeout=5)
        print(f"✅ Webhook Server: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        return True
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to {webhook_url}")
        print("   Make sure:")
        print("   1. Bot is running (python main.py)")
        print("   2. Check firewall and port forwarding\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_buy_alert(webhook_url, symbol="XAUUSD", lot_size=0.1):
    """Test lệnh BUY"""
    print_header("📈 BUY ALERT TEST")
    
    payload = {
        "action": "BUY",
        "symbol": symbol,
        "lot_size": lot_size,
        "stop_loss": 10000,
        "take_profit": 20000
    }
    
    print(f"Sending BUY alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ BUY Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200")
            print(f"\nDiagnostics:")
            print(f"   1. Check if bot is running: python check_bot.py")
            print(f"   2. Check webhook URL: {webhook_url}")
            print(f"   3. Check JSON format:")
            print(f"      - 'action' should be: BUY, SELL, CLOSE BUY, CLOSE SELL, or CLOSE")
            print(f"      - 'symbol' should be valid (e.g., XAUUSD, EURUSD)")
            print(f"      - 'lot_size' should be a number (e.g., 0.1, 0.5)")
            print(f"      - 'stop_loss' and 'take_profit' should be numbers\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"\nFixes:")
        print(f"   1. Start bot: python main.py")
        print(f"   2. Check Port Forwarding is configured")
        print(f"   3. Check Windows Firewall allows Python\n")
        return False
    except requests.exceptions.Timeout:
        print(f"❌ Webhook request timeout")
        print(f"   The bot took too long to respond\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_sell_alert(webhook_url, symbol="XAUUSD", lot_size=0.1):
    """Test lệnh SELL"""
    print_header("📉 SELL ALERT TEST")
    
    payload = {
        "action": "SELL",
        "symbol": symbol,
        "lot_size": lot_size,
        "stop_loss": 10000,
        "take_profit": 20000
    }
    
    print(f"Sending SELL alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ SELL Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_close_buy_alert(webhook_url):
    """Test đóng vị trí BUY"""
    print_header("🔐 CLOSE BUY POSITION TEST")
    
    payload = {
        "action": "CLOSE BUY"
    }
    
    print(f"Sending CLOSE BUY alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ CLOSE BUY Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_close_sell_alert(webhook_url):
    """Test đóng vị trí SELL"""
    print_header("🔐 CLOSE SELL POSITION TEST")
    
    payload = {
        "action": "CLOSE SELL"
    }
    
    print(f"Sending CLOSE SELL alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ CLOSE SELL Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_trend_buy_alert(webhook_url):
    """Test TREND BUY (đóng tất cả lệnh SELL)"""
    print_header("📈 TREND BUY ALERT TEST (Close all SELL)")
    
    payload = {
        "action": "TREND_BUY"
    }
    
    print(f"Sending TREND BUY alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ TREND BUY Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_trend_sell_alert(webhook_url):
    """Test TREND SELL (đóng tất cả lệnh BUY)"""
    print_header("📉 TREND SELL ALERT TEST (Close all BUY)")
    
    payload = {
        "action": "TREND_SELL"
    }
    
    print(f"Sending TREND SELL alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ TREND SELL Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def test_trend_price_alert(webhook_url):
    """Test TREND_PRICE (mở 2 lệnh dựa trên trend gần nhất)"""
    print_header("💹 TREND_PRICE ALERT TEST (Open 2 positions based on trend)")
    
    payload = {
        "action": "TREND_PRICE"
    }
    
    print(f"Sending TREND_PRICE alert...")
    print(f"Payload: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        
        if response.status_code == 200:
            print("✅ TREND_PRICE Alert executed successfully\n")
            return True
        else:
            print("❌ Alert failed")
            print(f"   Status Code: {response.status_code}")
            print(f"   Expected: 200\n")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to webhook")
        print(f"   URL: {webhook_url}")
        print(f"   Start bot: python main.py\n")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def get_bot_status(webhook_url):
    """Lấy trạng thái bot"""
    print_header("📊 BOT STATUS")
    
    try:
        response = requests.get(
            webhook_url.replace('/alert', '/status'),
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"Status: {data.get('status')}")
            print(f"Connected: {data.get('connected')}")
            print(f"Symbol: {data.get('symbol')}")
            print(f"Lot Size: {data.get('lot_size')}")
            print(f"Stop Loss: {data.get('stop_loss')} pips")
            print(f"Take Profit: {data.get('take_profit')} pips")
            print(f"Open Positions: {data.get('open_positions')}\n")
            
            if 'account' in data and data['account']:
                print("Account Info:")
                print(f"  Balance: ${data['account'].get('balance')}")
                print(f"  Equity: ${data['account'].get('equity')}")
                print(f"  Profit: ${data['account'].get('profit')}\n")
            
            return True
        else:
            print(f"❌ Error: {response.status_code}\n")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def get_alert_history(webhook_url, limit=5):
    """Lấy lịch sử alert"""
    print_header(f"📜 ALERT HISTORY (Last {limit})")
    
    try:
        response = requests.get(
            webhook_url.replace('/alert', f'/history?limit={limit}'),
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            history = data.get('history', [])
            
            if not history:
                print("No alerts yet\n")
                return True
            
            for i, alert in enumerate(history, 1):
                print(f"\n{i}. {alert.get('timestamp')}")
                print(f"   Status: {alert.get('status')}")
                print(f"   Action: {alert.get('data', {}).get('action')}")
                print(f"   Symbol: {alert.get('data', {}).get('symbol')}")
            
            print(f"\nTotal: {data.get('total')} alerts\n")
            return True
        else:
            print(f"❌ Error: {response.status_code}\n")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")
        return False

def interactive_test():
    """Test interaktif"""
    print_header("🤖 TRADINGVIEW WEBHOOK TESTER")
    
    # Nhập webhook URL
    webhook_url = input("Enter webhook URL (default: http://localhost:80/alert): ").strip()
    if not webhook_url:
        webhook_url = "http://localhost:80/alert"
    
    # Menu
    while True:
        print("\n" + "="*60)
        print("  MENU")
        print("="*60)
        print("1. Test connection")
        print("2. Get bot status")
        print("3. Test BUY alert")
        print("4. Test SELL alert")
        print("5. Test CLOSE BUY alert")
        print("6. Test CLOSE SELL alert")
        print("7. Test TREND BUY alert")
        print("8. Test TREND SELL alert")
        print("9. Test TREND PRICE alert")
        print("10. View alert history")
        print("11. Exit")
        print("="*60 + "\n")
        
        choice = input("Choose option (1-11): ").strip()
        
        if choice == "1":
            test_webhook_connection(webhook_url)
        elif choice == "2":
            get_bot_status(webhook_url)
        elif choice == "3":
            symbol = input("Enter symbol (default: XAUUSD): ").strip() or "XAUUSD"
            lot_size = input("Enter lot size (default: 0.1): ").strip()
            lot_size = float(lot_size) if lot_size else 0.1
            test_buy_alert(webhook_url, symbol, lot_size)
        elif choice == "4":
            symbol = input("Enter symbol (default: XAUUSD): ").strip() or "XAUUSD"
            lot_size = input("Enter lot size (default: 0.1): ").strip()
            lot_size = float(lot_size) if lot_size else 0.1
            test_sell_alert(webhook_url, symbol, lot_size)
        elif choice == "5":
            test_close_buy_alert(webhook_url)
        elif choice == "6":
            test_close_sell_alert(webhook_url)
        elif choice == "7":
            test_trend_buy_alert(webhook_url)
        elif choice == "8":
            test_trend_sell_alert(webhook_url)
        elif choice == "9":
            test_trend_price_alert(webhook_url)
        elif choice == "10":
            limit = input("Enter limit (default: 10): ").strip()
            limit = int(limit) if limit else 10
            get_alert_history(webhook_url, limit)
        elif choice == "11":
            print("\nGoodbye! 👋\n")
            break
        else:
            print("❌ Invalid option\n")

def automated_test(webhook_url):
    """Test tự động đầy đủ"""
    print_header("🚀 AUTOMATED FULL TEST")
    
    results = {
        "connection": test_webhook_connection(webhook_url),
        "status": get_bot_status(webhook_url),
    }
    
    # Chỉ test trade nếu kết nối thành công
    if results["connection"]:
        input("\nPress Enter to continue with trade tests (hoặc Ctrl+C để dừng)...")
        results["buy"] = test_buy_alert(webhook_url)
        time.sleep(2)
        results["status_after_buy"] = get_bot_status(webhook_url)
        time.sleep(2)
        results["close_buy"] = test_close_buy_alert(webhook_url)
        time.sleep(2)
        results["close_sell"] = test_close_sell_alert(webhook_url)
        time.sleep(2)
        results["trend_buy"] = test_trend_buy_alert(webhook_url)
        time.sleep(2)
        results["trend_sell"] = test_trend_sell_alert(webhook_url)
        time.sleep(2)
        results["trend_price"] = test_trend_price_alert(webhook_url)
    
    # Summary
    print_header("📋 TEST SUMMARY")
    for test, result in results.items():
        status = "✅" if result else "❌"
        print(f"{status} {test}: {'PASS' if result else 'FAIL'}")
    print()

if __name__ == "__main__":
    import sys
    
    print("\n" + "="*60)
    print("  TradingView Webhook Tester")
    print("="*60 + "\n")
    
    if len(sys.argv) > 1:
        # Mode tự động từ command line
        webhook_url = sys.argv[1]
        automated_test(webhook_url)
    else:
        # Mode interaktif
        interactive_test()
