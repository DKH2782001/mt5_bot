"""
File chính - Khởi động Trading Bot
Gọi lại các module: mt5_handler và tradingview_webhook
"""
import sys
import os
import socket
from mt5_handler import MT5Handler
from tradingview_webhook import TradingViewWebhook

def get_local_ip():
    """Lấy địa chỉ IP cục bộ"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def get_public_ip_info():
    """Hiển thị hướng dẫn lấy public IP"""
    return {
        "note": "Để lấy Public IP, truy cập: https://www.whatismyipaddress.com/",
        "local_ip": get_local_ip(),
        "port": 80
    }

def main():
    print("\n" + "="*70)
    print("   [BOT] TradingView to MT5 Trading Bot - Main Launcher")
    print("="*70 + "\n")
    
    # Cấu hình ban đầu
    CONFIG = {
        "symbol": "XAUUSD",
        "lot_size": 0.1,
        "stop_loss": 10000,
        "take_profit": 20000,
        "webhook_port": 80,
        "public_ip": "42.116.163.188"  # Webhook URL của bạn
    }
    
    print("[CONFIG] Configuration:")
    print(f"   Symbol: {CONFIG['symbol']}")
    print(f"   Lot Size: {CONFIG['lot_size']}")
    print(f"   Stop Loss: {CONFIG['stop_loss']} pips")
    print(f"   Take Profit: {CONFIG['take_profit']} pips")
    print(f"   Webhook Port: {CONFIG['webhook_port']}\n")
    
    # Bước 1: Khởi tạo MT5 Handler
    print("[STEP-1] Initializing MT5 Handler...")
    print("-" * 70)
    
    mt5_handler = MT5Handler(
        symbol=CONFIG['symbol'],
        lot_size=CONFIG['lot_size'],
        stop_loss=CONFIG['stop_loss'],
        take_profit=CONFIG['take_profit']
    )
    
    # Bước 2: Kết nối MT5
    print("\n[STEP-2] Connecting to MT5...")
    print("-" * 70)
    
    if not mt5_handler.connect():
        print("\n[ERROR] Failed to connect to MT5")
        print("Please make sure:")
        print("   1. MT5 Terminal is running")
        print("   2. Your account is logged in")
        print("   3. MetaTrader5 library is installed correctly")
        return
    
    # Bước 3: Khởi tạo Webhook
    print("\n[STEP-3] Initializing TradingView Webhook...")
    print("-" * 70)
    
    webhook = TradingViewWebhook(mt5_handler, port=CONFIG['webhook_port'])
    
    # Thông tin IP
    ip_info = get_public_ip_info()
    
    print("\n[STEP-4] Webhook Server Information")
    print("-" * 70)
    print(f"\n[URLS] Webhook URL for TradingView:")
    print(f"   Local (Debug):  http://localhost:{CONFIG['webhook_port']}/alert")
    print(f"   Local Network:  http://{ip_info['local_ip']}:{CONFIG['webhook_port']}/alert")
    print(f"   [PUBLIC] PUBLIC URL:  http://{CONFIG['public_ip']}:{CONFIG['webhook_port']}/alert")
    print(f"   [OK] Use this URL in TradingView Alert:")
    print(f"      http://{CONFIG['public_ip']}:{CONFIG['webhook_port']}/alert")
    print()
    
    # Bước 5: Chạy Webhook Server
    print("[STEP-5] Starting Webhook Server...")
    print("-" * 70)
    print(f"\n[OK] Server running on http://0.0.0.0:{CONFIG['webhook_port']}")
    print(f"   Public URL: http://{CONFIG['public_ip']}:{CONFIG['webhook_port']}/alert")
    print(f"   Press Ctrl+C to stop\n")
    
    try:
        webhook.run()
    except KeyboardInterrupt:
        print("\n\n[STOP] Bot stopped by user")
    except Exception as e:
        print(f"\n[ERROR] Error: {str(e)}")
    finally:
        print("\nCleaning up...")
        mt5_handler.disconnect()
        print("[OK] Bot shutdown complete")

if __name__ == "__main__":
    main()
