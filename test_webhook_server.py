"""
File test riêng - Kiểm tra TradingView Webhook
Chạy webhook server: python test_webhook_server.py
Rồi trong terminal khác test: python test_webhook_client.py
"""
from tradingview_webhook import TradingViewWebhook
from mt5_handler import MT5Handler

def test_webhook_server():
    print("\n" + "="*60)
    print("   Testing TradingView Webhook Server")
    print("="*60 + "\n")
    
    # Khởi tạo MT5Handler
    print("Connecting to MT5...")
    handler = MT5Handler(symbol="EURUSD", lot_size=0.1)
    
    if not handler.connect():
        print("❌ Failed to connect to MT5")
        return
    
    # Khởi tạo Webhook
    print("\nInitializing Webhook Server...")
    webhook = TradingViewWebhook(handler, port=80)
    
    print("\n" + "="*60)
    print("Webhook Server is running!")
    print("="*60)
    print("\nTest endpoints:")
    print("   1. Health check:")
    print("      curl http://localhost:80/health")
    print("\n   2. Get status:")
    print("      curl http://localhost:80/status")
    print("\n   3. Get positions:")
    print("      curl http://localhost:80/positions")
    print("\n   4. Send BUY alert:")
    print('      curl -X POST http://localhost:80/alert \\')
    print('        -H "Content-Type: application/json" \\')
    print('        -d \'{"action": "BUY", "symbol": "EURUSD"}\'')
    print("\n   5. Send SELL alert:")
    print('      curl -X POST http://localhost:80/alert \\')
    print('        -H "Content-Type: application/json" \\')
    print('        -d \'{"action": "SELL", "symbol": "EURUSD"}\'')
    print("\n   6. Send CLOSE alert:")
    print('      curl -X POST http://localhost:80/alert \\')
    print('        -H "Content-Type: application/json" \\')
    print('        -d \'{"action": "CLOSE"}\'')
    print("\n   7. Get alert history:")
    print("      curl http://localhost:80/history")
    print("\n" + "="*60)
    print("Press Ctrl+C to stop the server")
    print("="*60 + "\n")
    
    try:
        webhook.run()
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
    finally:
        handler.disconnect()

if __name__ == "__main__":
    test_webhook_server()
