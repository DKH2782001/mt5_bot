"""
Thực hiện lệnh SELL XAUUSD với lot size 0.1
"""
from mt5_handler import MT5Handler

print("=" * 50)
print("Executing SELL XAUUSD 0.1")
print("=" * 50)

# Khởi tạo handler với XAUUSD và lot size 0.1
handler = MT5Handler(symbol="XAUUSD", lot_size=1.0, stop_loss=100, take_profit=200)

# Kết nối tới MT5
if handler.connect():
    print("\n" + "=" * 50)
    print("Account Information")
    print("=" * 50)
    account = handler.get_account_info()
    if account:
        for key, value in account.items():
            print(f"{key}: {value}")
    
    print("\n" + "=" * 50)
    print("Symbol Information - XAUUSD")
    print("=" * 50)
    symbol = handler.get_symbol_info()
    if symbol:
        for key, value in symbol.items():
            print(f"{key}: {value}")
    
    print("\n" + "=" * 50)
    print("Executing SELL Order")
    print("=" * 50)
    # Thực hiện lệnh SELL
    handler.open_position("SELL")
    
    print("\n" + "=" * 50)
    print("Open Positions After Trade")
    print("=" * 50)
    positions = handler.get_positions()
    if positions:
        for pos in positions:
            print(f"\nTicket: {pos['ticket']}")
            print(f"Symbol: {pos['symbol']}")
            print(f"Type: {pos['type']}")
            print(f"Volume: {pos['volume']}")
            print(f"Price Open: {pos['price_open']:.5f}")
            print(f"Price Current: {pos['price_current']:.5f}")
            print(f"Profit: {pos['profit']:.2f}")
    else:
        print("No open positions")
    
    handler.disconnect()
else:
    print("Failed to connect to MT5")
