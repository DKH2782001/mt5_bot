"""
File test client - Test TradingView Webhook
Chạy trong terminal khác khi webhook server đang chạy
Chạy: python test_webhook_client.py
"""
import requests
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:80"

def print_response(response, title):
    print(f"\n{'='*60}")
    print(f"📤 {title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        data = response.json()
        print("Response:")
        print(json.dumps(data, indent=2))
    except:
        print(f"Response: {response.text}")

def test_health():
    """Test health check endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print_response(response, "Health Check")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Health check failed: {str(e)}")
        return False

def test_status():
    """Test status endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/status")
        print_response(response, "Get Status")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Get status failed: {str(e)}")
        return False

def test_positions():
    """Test positions endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/positions")
        print_response(response, "Get Positions")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Get positions failed: {str(e)}")
        return False

def test_buy_alert():
    """Test BUY alert"""
    try:
        payload = {
            "action": "BUY",
            "symbol": "EURUSD",
            "lot_size": 0.1,
            "stop_loss": 10000,
            "take_profit": 20000
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send BUY Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ BUY alert failed: {str(e)}")
        return False

def test_sell_alert():
    """Test SELL alert"""
    try:
        payload = {
            "action": "SELL",
            "symbol": "EURUSD",
            "lot_size": 0.1,
            "stop_loss": 10000,
            "take_profit": 20000
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send SELL Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ SELL alert failed: {str(e)}")
        return False

def test_close_buy_alert():
    """Test CLOSE BUY alert"""
    try:
        payload = {
            "action": "CLOSE BUY"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send CLOSE BUY Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ CLOSE BUY alert failed: {str(e)}")
        return False

def test_close_sell_alert():
    """Test CLOSE SELL alert"""
    try:
        payload = {
            "action": "CLOSE SELL"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send CLOSE SELL Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ CLOSE SELL alert failed: {str(e)}")
        return False

def test_trend_buy_alert():
    """Test TREND BUY alert (close all SELL positions)"""
    try:
        payload = {
            "action": "TREND_BUY"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send TREND BUY Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ TREND BUY alert failed: {str(e)}")
        return False

def test_trend_sell_alert():
    """Test TREND SELL alert (close all BUY positions)"""
    try:
        payload = {
            "action": "TREND_SELL"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send TREND SELL Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ TREND SELL alert failed: {str(e)}")
        return False

def test_trend_price_alert():
    """Test TREND PRICE alert (open 2 positions based on latest trend)"""
    try:
        payload = {
            "action": "TREND_PRICE"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send TREND PRICE Alert")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ TREND PRICE alert failed: {str(e)}")
        return False

def test_invalid_alert():
    """Test invalid alert"""
    try:
        payload = {
            "action": "INVALID"
        }
        response = requests.post(f"{BASE_URL}/alert", json=payload)
        print_response(response, "Send INVALID Alert (should fail)")
        return response.status_code == 400
    except Exception as e:
        print(f"❌ Invalid alert test failed: {str(e)}")
        return False

def test_history():
    """Test alert history"""
    try:
        response = requests.get(f"{BASE_URL}/history?limit=10")
        print_response(response, "Get Alert History")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Get history failed: {str(e)}")
        return False

def main():
    print("\n" + "="*60)
    print("   TradingView Webhook Client Test")
    print("="*60)
    print(f"Testing endpoint: {BASE_URL}\n")
    
    # Kiểm tra server có chạy không
    print("Checking if server is running...")
    try:
        requests.get(f"{BASE_URL}/health", timeout=2)
        print("✅ Server is running\n")
    except:
        print("❌ Server is not running!")
        print("Please start the webhook server first:")
        print("   python test_webhook_server.py\n")
        return
    
    # Chạy các test
    tests = [
        ("Health Check", test_health),
        ("Get Status", test_status),
        ("Get Positions", test_positions),
        ("Send BUY Alert", test_buy_alert),
        ("Send SELL Alert", test_sell_alert),
        ("Send CLOSE BUY Alert", test_close_buy_alert),
        ("Send CLOSE SELL Alert", test_close_sell_alert),
        ("Send TREND BUY Alert", test_trend_buy_alert),
        ("Send TREND SELL Alert", test_trend_sell_alert),
        ("Send TREND PRICE Alert", test_trend_price_alert),
        ("Send Invalid Alert", test_invalid_alert),
        ("Get Alert History", test_history),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n⏳ Running: {test_name}...")
        result = test_func()
        results.append((test_name, result))
        time.sleep(1)  # Delay giữa các test
    
    # In kết quả tóm tắt
    print("\n" + "="*60)
    print("   Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
