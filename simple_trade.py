"""
Kết nối MT5 và mở lệnh BUY/SELL cơ bản với lot size 1.0
"""
from mt5_handler import MT5Handler

print("=" * 60)
print("MT5 Trading - BUY/SELL Basic Orders (Lot Size 1.0)")
print("=" * 60)

# Khởi tạo handler với XAUUSD và lot size 1.0
handler = MT5Handler(symbol="XAUUSD", lot_size=1.0, stop_loss=100, take_profit=200)

# Kết nối tới MT5
if handler.connect():
    print("\n" + "=" * 60)
    print("Thông tin Account")
    print("=" * 60)
    account = handler.get_account_info()
    if account:
        for key, value in account.items():
            print(f"{key}: {value}")
    
    print("\n" + "=" * 60)
    print("Thông tin Symbol - XAUUSD")
    print("=" * 60)
    symbol = handler.get_symbol_info()
    if symbol:
        for key, value in symbol.items():
            print(f"{key}: {value}")
    
    print("\n" + "=" * 60)
    print("Mở lệnh BUY")
    print("=" * 60)
    handler.open_position("BUY")
    
    print("\n" + "=" * 60)
    print("Mở lệnh SELL")
    print("=" * 60)
    handler.open_position("SELL")
    
    print("\n" + "=" * 60)
    print("Danh sách vị trí mở")
    print("=" * 60)
    positions = handler.get_positions()
    if positions:
        for i, pos in enumerate(positions, 1):
            print(f"\nVị trí {i}:")
            print(f"  Ticket: {pos['ticket']}")
            print(f"  Symbol: {pos['symbol']}")
            print(f"  Type: {pos['type']}")
            print(f"  Volume: {pos['volume']}")
            print(f"  Price Open: {pos['price_open']:.5f}")
            print(f"  Price Current: {pos['price_current']:.5f}")
            print(f"  SL: {pos['sl']:.5f}")
            print(f"  TP: {pos['tp']:.5f}")
            print(f"  Profit: {pos['profit']:.2f}")
            print(f"  Open Time: {pos['open_time']}")
    else:
        print("Không có vị trí mở")
    
    handler.disconnect()
else:
    print("❌ Kết nối MT5 thất bại")
