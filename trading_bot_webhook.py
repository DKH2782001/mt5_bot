import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime, timedelta
from flask import Flask, request, jsonify
import json
import threading
import time

app = Flask(__name__)

class MT5TradingBot:
    def __init__(self, symbol="EURUSD", timeframe=mt5.TIMEFRAME_H1, ma_period=20):
        self.symbol = symbol
        self.timeframe = timeframe
        self.ma_period = ma_period
        self.lot_size = 0.1
        self.stop_loss = 10000
        self.take_profit = 20000
        self.is_running = False
        
    def connect(self):
        if not mt5.initialize():
            print("MT5 initialization failed")
            return False
        print("Connected to MT5")
        return True
    
    def get_candles(self, bars=100):
        rates = mt5.copy_rates_from_pos(self.symbol, self.timeframe, 0, bars)
        df = pd.DataFrame(rates)
        df['time'] = pd.to_datetime(df['time'], unit='s')
        return df
    
    def calculate_ma(self, df):
        df['MA'] = df['close'].rolling(window=self.ma_period).mean()
        return df
    
    def detect_crossover(self, df):
        df['crossover'] = 0
        for i in range(1, len(df)):
            if df['close'].iloc[i-1] <= df['MA'].iloc[i-1] and df['close'].iloc[i] > df['MA'].iloc[i]:
                df.loc[i, 'crossover'] = 1  # Buy signal
            elif df['close'].iloc[i-1] >= df['MA'].iloc[i-1] and df['close'].iloc[i] < df['MA'].iloc[i]:
                df.loc[i, 'crossover'] = -1  # Sell signal
        return df
    
    def open_position(self, signal_type, price=None):
        """
        signal_type: 1 for BUY, -1 for SELL
        price: optional price override
        """
        # Giới hạn tối đa 2 lệnh mở cùng lúc
        current_positions = mt5.positions_get(symbol=self.symbol)
        if current_positions and len(current_positions) >= 2:
            print(f"Max open positions reached for {self.symbol} (2)")
            return False

        symbol_info = mt5.symbol_info(self.symbol)
        if symbol_info is None:
            print(f"Symbol {self.symbol} not found")
            return False
        
        mt5.symbol_select(self.symbol, True)
        tick = mt5.symbol_info_tick(self.symbol)
        
        if signal_type == 1:  # Buy
            price = price or tick.ask
            sl = price - self.stop_loss * symbol_info.point
            tp = price + self.take_profit * symbol_info.point
            order_type = mt5.ORDER_TYPE_BUY
            signal_text = "BUY"
        else:  # Sell
            price = price or tick.bid
            sl = price + self.stop_loss * symbol_info.point
            tp = price - self.take_profit * symbol_info.point
            order_type = mt5.ORDER_TYPE_SELL
            signal_text = "SELL"
        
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
            print(f"Order failed: {result.comment}")
            return False
        
        print(f"Order executed: {signal_text} at {price}, Ticket: {result.order}")
        return True
    
    def close_position(self, position_id=None):
        """Close position by ticket or latest position"""
        positions = mt5.positions_get(symbol=self.symbol)
        if not positions:
            print("No open positions")
            return False
        
        position = positions[0] if not position_id else next((p for p in positions if p.ticket == position_id), positions[0])
        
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
            print(f"Close order failed: {result.comment}")
            return False
        
        print(f"Position closed: Ticket {position.ticket}")
        return True

    def close_positions_by_type(self, position_type):
        """Close all positions by type BUY/SELL"""
        position_type = position_type.upper()
        if position_type not in ("BUY", "SELL"):
            print(f"Invalid position type: {position_type}")
            return False

        positions = mt5.positions_get(symbol=self.symbol)
        if not positions:
            print("No open positions")
            return False

        target_type = mt5.ORDER_TYPE_BUY if position_type == "BUY" else mt5.ORDER_TYPE_SELL
        positions_to_close = [p for p in positions if p.type == target_type]

        if not positions_to_close:
            print(f"No {position_type} positions to close")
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
                print(f"Close {position_type} order failed: {result.comment}")
                continue

            print(f"{position_type} position closed: Ticket {position.ticket}")

        return not any_failed

# Initialize bot
bot = MT5TradingBot(symbol="EURUSD", timeframe=mt5.TIMEFRAME_H1, ma_period=20)
alert_history = []

def get_latest_trend():
    """Lấy trend gần nhất từ lịch sử alert"""
    for alert in reversed(alert_history):
        action = alert.get('action', '').upper()
        if action in ("TREND_BUY", "TREND_SELL"):
            return action
    return None

def get_latest_trade_action():
    """Lấy BUY/SELL gần nhất từ lịch sử alert"""
    for alert in reversed(alert_history):
        action = alert.get('action', '').upper()
        if action in ("BUY", "SELL"):
            return action
    return None


@app.route('/alert', methods=['POST'])
def receive_alert():
    """
    Nhận alert từ TradingView
    Format JSON:
    {
        "action": "BUY" hoặc "SELL" hoặc "CLOSE BUY" hoặc "CLOSE SELL" hoặc "TREND_BUY" hoặc "TREND_SELL" hoặc "CLOSE",
        "symbol": "EURUSD",
        "lot_size": 0.1 (optional),
        "stop_loss": 100 (optional),
        "take_profit": 200 (optional)
    }
    """
    try:
        data = request.get_json()
        print(f"Alert received: {data}")
        
        # Track alert history
        alert_history.append({
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "action": data.get('action', ''),
            "data": data
        })
        
        action = data.get('action', '').upper()
        symbol = data.get('symbol', bot.symbol)
        
        # Update bot parameters if provided
        if 'lot_size' in data:
            bot.lot_size = float(data['lot_size'])
        if 'stop_loss' in data:
            bot.stop_loss = float(data['stop_loss'])
        if 'take_profit' in data:
            bot.take_profit = float(data['take_profit'])
        
        bot.symbol = symbol
        
        # Execute trade
        if action == "BUY":
            latest_trend = get_latest_trend()
            if latest_trend == "TREND_SELL":
                return jsonify({
                    "status": "info",
                    "message": "BUY ignored due to TREND_SELL",
                    "trend": latest_trend
                }), 200
            if bot.open_position(1):
                return jsonify({"status": "success", "message": "Buy order executed"}), 200
            else:
                return jsonify({"status": "error", "message": "Buy order failed"}), 400
        
        elif action == "SELL":
            latest_trend = get_latest_trend()
            if latest_trend == "TREND_BUY":
                return jsonify({
                    "status": "info",
                    "message": "SELL ignored due to TREND_BUY",
                    "trend": latest_trend
                }), 200
            if bot.open_position(-1):
                return jsonify({"status": "success", "message": "Sell order executed"}), 200
            else:
                return jsonify({"status": "error", "message": "Sell order failed"}), 400
        
        elif action in ("CLOSE BUY", "CLOSE SELL", "TREND_BUY", "TREND_SELL"):
            is_trend = action in ("TREND_BUY", "TREND_SELL")
            if is_trend:
                close_side = "SELL" if action == "TREND_BUY" else "BUY"
            else:
                close_side = "BUY" if action == "CLOSE BUY" else "SELL"
            close_ok = bot.close_positions_by_type(close_side)
            extra_action = None

            if is_trend:
                previous_action = None
                for alert in reversed(alert_history[:-1]):
                    previous_action = alert.get('action', '').upper()
                    if previous_action:
                        break

                if previous_action not in ("CLOSE BUY", "CLOSE SELL"):
                    latest_trade_action = get_latest_trade_action()
                    if action == "TREND_SELL" and latest_trade_action == "SELL":
                        extra_action = "SELL"
                    elif action == "TREND_BUY" and latest_trade_action == "BUY":
                        extra_action = "BUY"

                    if extra_action:
                        extra_signal = 1 if extra_action == "BUY" else -1
                        if not bot.open_position(extra_signal):
                            return jsonify({
                                "status": "error",
                                "message": f"{action} close attempted but {extra_action} order failed"
                            }), 400

            return jsonify({
                "status": "success",
                "message": f"{action} executed",
                "close_executed": bool(close_ok),
                "extra_action": extra_action
            }), 200

        elif action == "CLOSE":
            if bot.close_position():
                return jsonify({"status": "success", "message": "Position closed"}), 200
            else:
                return jsonify({"status": "error", "message": "Close order failed"}), 400
        
        elif action == "TREND_PRICE":
            # Lấy trend gần nhất từ lịch sử
            latest_trend = get_latest_trend()
            
            if not latest_trend:
                print("No trend found in alert history")
                return jsonify({"status": "error", "message": "No trend found in history"}), 400
            
            print(f"Processing TREND_PRICE based on latest trend: {latest_trend}")
            trade_action = 1 if latest_trend == "TREND_BUY" else -1  # 1 for BUY, -1 for SELL
            trade_action_str = "BUY" if latest_trend == "TREND_BUY" else "SELL"
            
            # Mở 2 lệnh liên tục
            success_count = 0
            for i in range(2):
                print(f"Opening {trade_action_str} position {i+1}/2")
                if bot.open_position(trade_action):
                    success_count += 1
                    print(f"{trade_action_str} position {i+1} opened successfully")
                    time.sleep(1)  # Chờ 1 giây giữa các lệnh
                else:
                    print(f"{trade_action_str} position {i+1} failed")
            
            if success_count >= 2:
                return jsonify({
                    "status": "success",
                    "message": f"Opened 2 {trade_action_str} positions based on {latest_trend}",
                    "trend": latest_trend,
                    "positions_opened": success_count
                }), 200
            elif success_count > 0:
                return jsonify({
                    "status": "partial",
                    "message": f"Opened {success_count}/2 {trade_action_str} positions",
                    "trend": latest_trend,
                    "positions_opened": success_count
                }), 200
            else:
                return jsonify({
                    "status": "error",
                    "message": f"Failed to open {trade_action_str} positions"
                }), 400
        
        else:
            return jsonify({"status": "error", "message": f"Invalid action: {action}"}), 400
    
    except Exception as e:
        print(f"Error processing alert: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Kiểm tra trạng thái bot"""
    positions = mt5.positions_get(symbol=bot.symbol)
    return jsonify({
        "status": "running",
        "symbol": bot.symbol,
        "lot_size": bot.lot_size,
        "stop_loss": bot.stop_loss,
        "take_profit": bot.take_profit,
        "open_positions": len(positions) if positions else 0
    }), 200

@app.route('/positions', methods=['GET'])
def get_positions():
    """Lấy danh sách các vị trí mở"""
    positions = mt5.positions_get(symbol=bot.symbol)
    if not positions:
        return jsonify({"positions": []}), 200
    
    positions_list = []
    for pos in positions:
        positions_list.append({
            "ticket": pos.ticket,
            "symbol": pos.symbol,
            "type": "BUY" if pos.type == mt5.ORDER_TYPE_BUY else "SELL",
            "volume": pos.volume,
            "price_open": pos.price_open,
            "profit": pos.profit,
            "sl": pos.sl,
            "tp": pos.tp
        })
    
    return jsonify({"positions": positions_list}), 200

if __name__ == "__main__":
    # Kết nối MT5
    if bot.connect():
        print("Bot is ready to receive alerts from TradingView")
        print("Server running on http://localhost:80")
        print("\nAlerts endpoint: POST http://your-ip:80/alert")
        print("Status endpoint: GET http://your-ip:80/status")
        print("Positions endpoint: GET http://your-ip:80/positions")
        
        # Chạy Flask server
        app.run(host='0.0.0.0', port=80, debug=False)
    else:
        print("Failed to connect to MT5")
