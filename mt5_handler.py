"""
Module xử lý kết nối và giao dịch MT5
"""
import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime

class MT5Handler:
    def __init__(self, symbol="XAUUSD", lot_size=1.0, stop_loss=10000, take_profit=20000):
        self.symbol = symbol
        self.lot_size = lot_size
        self.stop_loss = stop_loss
        self.take_profit = take_profit
        self.is_connected = False
        self.last_error = None
        
    def connect(self):
        """Kết nối tới MT5"""
        try:
            if not mt5.initialize(login=5044833050, server="MetaQuotes-Demo",password="El*1AnFm"):
                print("❌ MT5 initialization failed")
                print(f"   Error code: {mt5.last_error()}")
                return False
            
            # Kiểm tra account
            account_info = mt5.account_info()
            if account_info is None:
                print("❌ Cannot get account info")
                return False
            
            self.is_connected = True
            print(f"✅ Connected to MT5")
            print(f"   Account: {account_info.name}")
            print(f"   Balance: {account_info.balance}")
            print(f"   Equity: {account_info.equity}")
            return True
        
        except Exception as e:
            print(f"❌ Connection error: {str(e)}")
            return False
    
    def disconnect(self):
        """Ngắt kết nối MT5"""
        if self.is_connected:
            mt5.shutdown()
            self.is_connected = False
            print("✅ Disconnected from MT5")
    
    def set_parameters(self, symbol=None, lot_size=None, stop_loss=None, take_profit=None):
        """Cập nhật các thông số giao dịch"""
        if symbol:
            self.symbol = symbol
        if lot_size:
            self.lot_size = lot_size
        if stop_loss:
            self.stop_loss = stop_loss
        if take_profit:
            self.take_profit = take_profit
        
        print(f"📝 Updated parameters:")
        print(f"   Symbol: {self.symbol}")
        print(f"   Lot size: {self.lot_size}")
        print(f"   Stop loss: {self.stop_loss} pips")
        print(f"   Take profit: {self.take_profit} pips")
    
    def get_account_info(self):
        """Lấy thông tin account"""
        if not self.is_connected:
            return None
        
        account_info = mt5.account_info()
        return {
            "name": account_info.name,
            "balance": account_info.balance,
            "equity": account_info.equity,
            "profit": account_info.profit,
            "free_margin": account_info.margin_free,
            "used_margin": account_info.margin
        }
    
    def get_symbol_info(self):
        """Lấy thông tin symbol"""
        if not self.is_connected:
            return None
        
        symbol_info = mt5.symbol_info(self.symbol)
        if symbol_info is None:
            print(f"❌ Symbol {self.symbol} not found")
            return None
        
        return {
            "symbol": symbol_info.name,
            "bid": mt5.symbol_info_tick(self.symbol).bid,
            "ask": mt5.symbol_info_tick(self.symbol).ask,
            "point": symbol_info.point,
            "digits": symbol_info.digits
        }
    
    def open_position(self, action, price=None):
        """
        Mở vị trí giao dịch
        action: "BUY" hoặc "SELL"
        price: giá tùy chỉnh (nếu không có sẽ lấy giá hiện tại)
        """
        if not self.is_connected:
            print("❌ Not connected to MT5")
            return False

        # Giới hạn tối đa 2 lệnh mở cùng lúc
        current_positions = mt5.positions_get(symbol=self.symbol)
        if current_positions and len(current_positions) >= 2:
            print(f"❌ Max open positions reached for {self.symbol} (2)")
            self.last_error = {
                "retcode": "MAX_POSITIONS",
                "comment": "Max open positions reached",
                "request": {
                    "symbol": self.symbol,
                    "action": action
                }
            }
            return False
        
        symbol_info = mt5.symbol_info(self.symbol)
        if symbol_info is None:
            print(f"❌ Symbol {self.symbol} not found")
            return False
        
        mt5.symbol_select(self.symbol, True)
        tick = mt5.symbol_info_tick(self.symbol)
        
        action = action.upper()
        
        if action == "BUY":
            price = price or tick.ask
            sl = price - self.stop_loss * symbol_info.point
            tp = price + self.take_profit * symbol_info.point
            order_type = mt5.ORDER_TYPE_BUY
            action_text = "BUY ⬆️"
        elif action == "SELL":
            price = price or tick.bid
            sl = price + self.stop_loss * symbol_info.point
            tp = price - self.take_profit * symbol_info.point
            order_type = mt5.ORDER_TYPE_SELL
            action_text = "SELL ⬇️"
        else:
            print(f"❌ Invalid action: {action}")
            return False
        
        request_dict = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": self.symbol,
            "volume": self.lot_size,
            "type": order_type,
            "price": price,
            "sl": sl,
            "tp": tp,
            "deviation": 20,
            "magic": 123456,
            "comment": "TradingView Alert Bot",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        result = mt5.order_send(request_dict)
        
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            self.last_error = {
                "retcode": result.retcode,
                "comment": result.comment,
                "request": request_dict,
            }
            print(f"❌ {action_text} order failed")
            print(f"   Error Code: {result.retcode}")
            print(f"   Error: {result.comment}")
            print(f"   Request: {request_dict}")
            return False
        
        self.last_error = None
        print(f"✅ {action_text} order executed")
        print(f"   Symbol: {self.symbol}")
        print(f"   Volume: {self.lot_size}")
        print(f"   Price: {price:.5f}")
        print(f"   SL: {sl:.5f}")
        print(f"   TP: {tp:.5f}")
        print(f"   Ticket: {result.order}")
        return True
    
    def close_position(self, position_id=None):
        """Đóng vị trí giao dịch"""
        if not self.is_connected:
            print("❌ Not connected to MT5")
            return False
        
        positions = mt5.positions_get(symbol=self.symbol)
        if not positions:
            print(f"❌ No open positions for {self.symbol}")
            return False
        
        # Chọn vị trí để đóng
        if position_id:
            position = next((p for p in positions if p.ticket == position_id), None)
            if not position:
                print(f"❌ Position {position_id} not found")
                return False
        else:
            position = positions[0]
        
        mt5.symbol_select(self.symbol, True)
        tick = mt5.symbol_info_tick(self.symbol)
        
        order_type = mt5.ORDER_TYPE_SELL if position.type == mt5.ORDER_TYPE_BUY else mt5.ORDER_TYPE_BUY
        price = tick.bid if position.type == mt5.ORDER_TYPE_BUY else tick.ask
        
        close_request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": self.symbol,
            "volume": position.volume,
            "type": order_type,
            "position": position.ticket,
            "price": price,
            "deviation": 20,
            "magic": 123456,
            "comment": "TradingView Close Alert",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        result = mt5.order_send(close_request)
        
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            print(f"❌ Close position failed")
            print(f"   Error: {result.comment}")
            return False
        
        profit = position.profit
        print(f"✅ Position closed")
        print(f"   Ticket: {position.ticket}")
        print(f"   Type: {'BUY' if position.type == mt5.ORDER_TYPE_BUY else 'SELL'}")
        print(f"   Volume: {position.volume}")
        print(f"   Profit: {profit:.2f}")
        return True

    def close_positions_by_type(self, position_type):
        """Đóng tất cả vị trí theo loại BUY/SELL"""
        if not self.is_connected:
            print("❌ Not connected to MT5")
            return False

        position_type = position_type.upper()
        if position_type not in ("BUY", "SELL"):
            print(f"❌ Invalid position type: {position_type}")
            return False

        positions = mt5.positions_get(symbol=self.symbol)
        if not positions:
            print(f"❌ No open positions for {self.symbol}")
            return False

        target_type = mt5.ORDER_TYPE_BUY if position_type == "BUY" else mt5.ORDER_TYPE_SELL
        positions_to_close = [p for p in positions if p.type == target_type]

        if not positions_to_close:
            print(f"❌ No {position_type} positions to close for {self.symbol}")
            return False

        mt5.symbol_select(self.symbol, True)
        tick = mt5.symbol_info_tick(self.symbol)
        any_failed = False

        for position in positions_to_close:
            order_type = mt5.ORDER_TYPE_SELL if position.type == mt5.ORDER_TYPE_BUY else mt5.ORDER_TYPE_BUY
            price = tick.bid if position.type == mt5.ORDER_TYPE_BUY else tick.ask

            close_request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": self.symbol,
                "volume": position.volume,
                "type": order_type,
                "position": position.ticket,
                "price": price,
                "deviation": 20,
                "magic": 123456,
                "comment": "TradingView Close Alert",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }

            result = mt5.order_send(close_request)

            if result.retcode != mt5.TRADE_RETCODE_DONE:
                any_failed = True
                print(f"❌ Close {position_type} position failed")
                print(f"   Ticket: {position.ticket}")
                print(f"   Error: {result.comment}")
                continue

            profit = position.profit
            print(f"✅ {position_type} position closed")
            print(f"   Ticket: {position.ticket}")
            print(f"   Volume: {position.volume}")
            print(f"   Profit: {profit:.2f}")

        return not any_failed
    
    def get_positions(self):
        """Lấy danh sách vị trí mở"""
        if not self.is_connected:
            return []
        
        positions = mt5.positions_get(symbol=self.symbol)
        if not positions:
            return []
        
        positions_list = []
        for pos in positions:
            positions_list.append({
                "ticket": pos.ticket,
                "symbol": pos.symbol,
                "type": "BUY" if pos.type == mt5.ORDER_TYPE_BUY else "SELL",
                "volume": pos.volume,
                "price_open": pos.price_open,
                "price_current": pos.price_current,
                "profit": pos.profit,
                "sl": pos.sl,
                "tp": pos.tp,
                "open_time": datetime.fromtimestamp(pos.time).strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return positions_list


# Test kết nối MT5
if __name__ == "__main__":
    print("=" * 50)
    print("Testing MT5 Connection")
    print("=" * 50)
    
    handler = MT5Handler(symbol="EURUSD", lot_size=0.1, stop_loss=100, take_profit=200)
    
    # Test kết nối
    if handler.connect():
        print("\n" + "=" * 50)
        print("Account Information")
        print("=" * 50)
        account = handler.get_account_info()
        for key, value in account.items():
            print(f"{key}: {value}")
        
        print("\n" + "=" * 50)
        print("Symbol Information")
        print("=" * 50)
        symbol = handler.get_symbol_info()
        for key, value in symbol.items():
            print(f"{key}: {value}")
        
        print("\n" + "=" * 50)
        print("Open Positions")
        print("=" * 50)
        positions = handler.get_positions()
        if positions:
            for pos in positions:
                print(f"\nTicket: {pos['ticket']}")
                print(f"Type: {pos['type']}")
                print(f"Volume: {pos['volume']}")
                print(f"Profit: {pos['profit']:.2f}")
        else:
            print("No open positions")
        
        # handler.disconnect()
    else:
        print("Failed to connect to MT5")
