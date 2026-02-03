"""
File test riêng - Kiểm tra kết nối MT5
Chạy: python test_mt5_connection.py
"""
from mt5_handler import MT5Handler

def test_mt5_connection():
    print("\n" + "="*60)
    print("   Testing MT5 Connection")
    print("="*60 + "\n")
    
    # Khởi tạo handler
    handler = MT5Handler(symbol="EURUSD", lot_size=0.1, stop_loss=10000, take_profit=20000)
    
    # Test 1: Kết nối
    print("Test 1: Kết nối MT5")
    print("-" * 60)
    if not handler.connect():
        print("❌ Connection failed!")
        return False
    print("✅ Connection successful!\n")
    
    # Test 2: Lấy thông tin account
    print("Test 2: Lấy thông tin tài khoản")
    print("-" * 60)
    account = handler.get_account_info()
    if account:
        for key, value in account.items():
            print(f"   {key}: {value}")
        print("✅ Account info retrieved!\n")
    else:
        print("❌ Failed to get account info!\n")
        handler.disconnect()
        return False
    
    # Test 3: Lấy thông tin symbol
    print("Test 3: Lấy thông tin Symbol")
    print("-" * 60)
    symbol = handler.get_symbol_info()
    if symbol:
        for key, value in symbol.items():
            print(f"   {key}: {value}")
        print("✅ Symbol info retrieved!\n")
    else:
        print("❌ Failed to get symbol info!\n")
        handler.disconnect()
        return False
    
    # Test 4: Lấy danh sách vị trí mở
    print("Test 4: Lấy danh sách vị trí mở")
    print("-" * 60)
    positions = handler.get_positions()
    if positions:
        print(f"   Found {len(positions)} open position(s):")
        for i, pos in enumerate(positions, 1):
            print(f"\n   Position {i}:")
            for key, value in pos.items():
                print(f"      {key}: {value}")
        print("\n✅ Positions retrieved!\n")
    else:
        print("   No open positions\n")
        print("✅ Positions check complete!\n")
    
    # Test 5: Cập nhật thông số
    print("Test 5: Cập nhật thông số")
    print("-" * 60)
    handler.set_parameters(lot_size=0.2, stop_loss=150, take_profit=250)
    print("✅ Parameters updated!\n")
    
    # Ngắt kết nối
    handler.disconnect()
    
    print("="*60)
    print("✅ All tests passed!")
    print("="*60 + "\n")
    return True

if __name__ == "__main__":
    success = test_mt5_connection()
    if not success:
        print("="*60)
        print("❌ Tests failed!")
        print("="*60 + "\n")
