"""
Module xử lý TradingView Webhook
"""
from flask import Flask, request, jsonify
from datetime import datetime
import json
import time

class TradingViewWebhook:
    def __init__(self, mt5_handler, port=80):
        """
        Khởi tạo webhook server
        mt5_handler: instance của MT5Handler
        port: port để lắng nghe
        """
        self.mt5_handler = mt5_handler
        self.port = port
        self.app = Flask(__name__)
        self.setup_routes()
        self.alert_history = []
        self.last_open_position_time = None  # Track thời điểm BUY/SELL cuối cùng
    
    def get_latest_trend(self):
        """Lấy trend gần nhất từ lịch sử alert"""
        for alert in reversed(self.alert_history):
            action = alert.get('data', {}).get('action', '').upper()
            if action in ("TREND_BUY", "TREND_SELL"):
                return action
        return None

    def get_latest_trade_action(self):
        """Lấy BUY/SELL gần nhất từ lịch sử alert"""
        for alert in reversed(self.alert_history):
            action = alert.get('data', {}).get('action', '').upper()
            if action in ("BUY", "SELL"):
                return action
        return None
    
    def setup_routes(self):
        """Thiết lập các route cho Flask"""
        
        @self.app.route('/alert', methods=['GET', 'POST'])
        def receive_alert():
            """Nhận alert từ TradingView"""
            # Handle GET request (test from browser)
            if request.method == 'GET':
                return jsonify({
                    "status": "ok",
                    "message": "Webhook is running",
                    "note": "Use POST to send alerts",
                    "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }), 200
            
            # Handle POST request (from TradingView)
            try:
                data = request.get_json()
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                print(f"\n{'='*50}")
                print(f"[ALERT] Alert received at {timestamp}")
                print(f"{'='*50}")
                print(f"Payload: {json.dumps(data, indent=2)}")
                
                # Lưu vào lịch sử
                self.alert_history.append({
                    "timestamp": timestamp,
                    "data": data,
                    "status": "received"
                })
                
                # Lấy action
                action = data.get('action', '').upper()
                
                if not action:
                    return jsonify({
                        "status": "error",
                        "message": "Missing 'action' field"
                    }), 400
                
                # Cập nhật thông số nếu có
                if 'symbol' in data:
                    self.mt5_handler.symbol = data['symbol']
                if 'lot_size' in data:
                    self.mt5_handler.lot_size = float(data['lot_size'])
                if 'stop_loss' in data:
                    self.mt5_handler.stop_loss = float(data['stop_loss'])
                if 'take_profit' in data:
                    self.mt5_handler.take_profit = float(data['take_profit'])
                
                # Xử lý action
                if action == "BUY":
                    latest_trend = self.get_latest_trend()
                    if latest_trend == "TREND_SELL":
                        self.alert_history[-1]["status"] = "skipped"
                        return jsonify({
                            "status": "info",
                            "message": "BUY ignored due to TREND_SELL",
                            "trend": latest_trend,
                            "timestamp": timestamp
                        }), 200
                    price = data.get('price', None)
                    if self.mt5_handler.open_position("BUY", price):
                        self.last_open_position_time = time.time()  # Track thời điểm BUY
                        self.alert_history[-1]["status"] = "executed"
                        return jsonify({
                            "status": "success",
                            "message": "Buy order executed",
                            "timestamp": timestamp
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        error_info = getattr(self.mt5_handler, "last_error", None) or {}
                        return jsonify({
                            "status": "error",
                            "message": "Buy order failed",
                            "retcode": error_info.get("retcode"),
                            "detail": error_info.get("comment"),
                            "request": error_info.get("request")
                        }), 400
                
                elif action == "SELL":
                    latest_trend = self.get_latest_trend()
                    if latest_trend == "TREND_BUY":
                        self.alert_history[-1]["status"] = "skipped"
                        return jsonify({
                            "status": "info",
                            "message": "SELL ignored due to TREND_BUY",
                            "trend": latest_trend,
                            "timestamp": timestamp
                        }), 200
                    price = data.get('price', None)
                    if self.mt5_handler.open_position("SELL", price):
                        self.last_open_position_time = time.time()  # Track thời điểm SELL
                        self.alert_history[-1]["status"] = "executed"
                        return jsonify({
                            "status": "success",
                            "message": "Sell order executed",
                            "timestamp": timestamp
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        error_info = getattr(self.mt5_handler, "last_error", None) or {}
                        return jsonify({
                            "status": "error",
                            "message": "Sell order failed",
                            "retcode": error_info.get("retcode"),
                            "detail": error_info.get("comment"),
                            "request": error_info.get("request")
                        }), 400
                
                elif action in ("CLOSE BUY", "CLOSE SELL", "TREND_BUY", "TREND_SELL"):
                    if action in ("TREND_BUY", "TREND_SELL"):
                        close_side = "SELL" if action == "TREND_BUY" else "BUY"
                    else:
                        close_side = "BUY" if action == "CLOSE BUY" else "SELL"

                    # Kiểm tra xem có BUY/SELL vừa được thực hiện trong 3 giây không
                    if self.last_open_position_time is not None:
                        time_diff = time.time() - self.last_open_position_time
                        if time_diff < 3:  # Nếu < 3 giây, bỏ qua CLOSE
                            print(f"\n{'='*50}")
                            print(f"[SKIP] {action} alert ignored")
                            print(f"{'='*50}")
                            print(f"Reason: BUY/SELL vừa được thực hiện {time_diff:.2f}s trước")
                            print(f"Giữ nguyên lệnh BUY/SELL hiện tại\n")
                            self.alert_history[-1]["status"] = "skipped"
                            return jsonify({
                                "status": "info",
                                "message": f"{action} alert skipped - keeping open position",
                                "reason": f"BUY/SELL executed {time_diff:.2f}s ago",
                                "timestamp": timestamp
                            }), 200

                    # Thực hiện CLOSE theo loại nếu không có BUY/SELL gần đây
                    close_ok = self.mt5_handler.close_positions_by_type(close_side)
                    latest_trade_action = self.get_latest_trade_action()
                    extra_action = None

                    if action in ("TREND_BUY", "TREND_SELL"):
                        previous_action = None
                        for alert in reversed(self.alert_history[:-1]):
                            previous_action = alert.get('data', {}).get('action', '').upper()
                            if previous_action:
                                break

                        if previous_action not in ("CLOSE BUY", "CLOSE SELL"):
                            if action == "TREND_SELL" and latest_trade_action == "SELL":
                                extra_action = "SELL"
                            elif action == "TREND_BUY" and latest_trade_action == "BUY":
                                extra_action = "BUY"

                            if extra_action:
                                if not self.mt5_handler.open_position(extra_action, None):
                                    self.alert_history[-1]["status"] = "failed"
                                    return jsonify({
                                        "status": "error",
                                        "message": f"{action} close attempted but {extra_action} order failed"
                                    }), 400

                    self.alert_history[-1]["status"] = "executed"
                    return jsonify({
                        "status": "success",
                        "message": f"{action} executed",
                        "timestamp": timestamp,
                        "close_executed": bool(close_ok),
                        "extra_action": extra_action
                    }), 200

                elif action == "CLOSE":
                    # Kiểm tra xem có BUY/SELL vừa được thực hiện trong 3 giây không
                    if self.last_open_position_time is not None:
                        time_diff = time.time() - self.last_open_position_time
                        if time_diff < 3:  # Nếu < 3 giây, bỏ qua CLOSE
                            print(f"\n{'='*50}")
                            print(f"[SKIP] CLOSE alert ignored")
                            print(f"{'='*50}")
                            print(f"Reason: BUY/SELL vừa được thực hiện {time_diff:.2f}s trước")
                            print(f"Giữ nguyên lệnh BUY/SELL hiện tại\n")
                            self.alert_history[-1]["status"] = "skipped"
                            return jsonify({
                                "status": "info",
                                "message": "CLOSE alert skipped - keeping open position",
                                "reason": f"BUY/SELL executed {time_diff:.2f}s ago",
                                "timestamp": timestamp
                            }), 200
                    
                    # Thực hiện CLOSE nếu không có BUY/SELL gần đây
                    position_id = data.get('position_id', None)
                    if self.mt5_handler.close_position(position_id):
                        self.alert_history[-1]["status"] = "executed"
                        return jsonify({
                            "status": "success",
                            "message": "Position closed",
                            "timestamp": timestamp
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        return jsonify({
                            "status": "error",
                            "message": "Close position failed"
                        }), 400
                
                elif action == "TREND_PRICE":
                    # Lấy trend gần nhất từ lịch sử
                    latest_trend = self.get_latest_trend()
                    
                    if not latest_trend:
                        print(f"No trend found in alert history")
                        self.alert_history[-1]["status"] = "failed"
                        return jsonify({
                            "status": "error",
                            "message": "No trend found in history"
                        }), 400
                    
                    print(f"Processing TREND_PRICE based on latest trend: {latest_trend}")
                    trade_action = "BUY" if latest_trend == "TREND_BUY" else "SELL"
                    
                    # Mở 2 lệnh liên tục
                    success_count = 0
                    for i in range(2):
                        print(f"Opening {trade_action} position {i+1}/2")
                        if self.mt5_handler.open_position(trade_action, None):
                            self.last_open_position_time = time.time()
                            success_count += 1
                            print(f"{trade_action} position {i+1} opened successfully")
                            time.sleep(1)  # Chờ 1 giây giữa các lệnh
                        else:
                            print(f"{trade_action} position {i+1} failed")
                    
                    if success_count >= 2:
                        self.alert_history[-1]["status"] = "executed"
                        return jsonify({
                            "status": "success",
                            "message": f"Opened 2 {trade_action} positions based on {latest_trend}",
                            "timestamp": timestamp,
                            "symbol": self.mt5_handler.symbol,
                            "trend": latest_trend,
                            "positions_opened": success_count
                        }), 200
                    elif success_count > 0:
                        self.alert_history[-1]["status"] = "partial"
                        return jsonify({
                            "status": "partial",
                            "message": f"Opened {success_count}/2 {trade_action} positions",
                            "timestamp": timestamp,
                            "symbol": self.mt5_handler.symbol,
                            "trend": latest_trend,
                            "positions_opened": success_count
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        return jsonify({
                            "status": "error",
                            "message": f"Failed to open {trade_action} positions",
                            "timestamp": timestamp
                        }), 400
                
                else:
                    self.alert_history[-1]["status"] = "invalid"
                    return jsonify({
                        "status": "error",
                        "message": f"Invalid action: {action}"
                    }), 400
            
            except Exception as e:
                print(f"❌ Error processing alert: {str(e)}")
                self.alert_history.append({
                    "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    "data": request.get_json(),
                    "status": "error",
                    "error": str(e)
                })
                return jsonify({
                    "status": "error",
                    "message": str(e)
                }), 500
        
        @self.app.route('/status', methods=['GET'])
        def get_status():
            """Kiểm tra trạng thái bot"""
            account_info = self.mt5_handler.get_account_info()
            positions = self.mt5_handler.get_positions()
            
            return jsonify({
                "status": "running",
                "connected": self.mt5_handler.is_connected,
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "symbol": self.mt5_handler.symbol,
                "lot_size": self.mt5_handler.lot_size,
                "stop_loss": self.mt5_handler.stop_loss,
                "take_profit": self.mt5_handler.take_profit,
                "open_positions": len(positions),
                "account": account_info
            }), 200
        
        @self.app.route('/positions', methods=['GET'])
        def get_positions():
            """Lấy danh sách vị trí mở"""
            positions = self.mt5_handler.get_positions()
            return jsonify({
                "positions": positions,
                "count": len(positions)
            }), 200
        
        @self.app.route('/history', methods=['GET'])
        def get_history():
            """Lấy lịch sử alert"""
            limit = request.args.get('limit', 50, type=int)
            return jsonify({
                "history": self.alert_history[-limit:],
                "total": len(self.alert_history)
            }), 200
        
        @self.app.route('/health', methods=['GET'])
        def health_check():
            """Health check endpoint"""
            return jsonify({
                "status": "healthy",
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }), 200
        
        @self.app.route('/', methods=['GET'])
        def index():
            """Trang chủ"""
            return jsonify({
                "name": "TradingView MT5 Alert Bot",
                "version": "1.0",
                "endpoints": {
                    "POST /alert": "Nhận alert từ TradingView",
                    "GET /status": "Kiểm tra trạng thái bot",
                    "GET /positions": "Lấy danh sách vị trí mở",
                    "GET /history": "Lấy lịch sử alert",
                    "GET /health": "Health check"
                }
            }), 200
    
    def run(self):
        """Chạy webhook server"""
        print(f"\n{'='*50}")
        print("🚀 TradingView Webhook Server")
        print(f"{'='*50}")
        print(f"Server running on http://0.0.0.0:{self.port}")
        print(f"Public URL: http://your-public-ip:{self.port}/alert")
        print(f"\nEndpoints:")
        print(f"  POST /alert   - Nhận alert")
        print(f"  GET  /status  - Trạng thái")
        print(f"  GET  /positions - Vị trí mở")
        print(f"  GET  /history   - Lịch sử alert")
        print(f"  GET  /health    - Health check")
        print(f"{'='*50}\n")
        
        self.app.run(host='0.0.0.0', port=self.port, debug=False)


# Test webhook
if __name__ == "__main__":
    # Import MT5Handler để test
    from mt5_handler import MT5Handler
    
    # Khởi tạo handler
    handler = MT5Handler(symbol="EURUSD", lot_size=0.1)
    
    # Kết nối MT5
    if handler.connect():
        # Khởi tạo và chạy webhook
        webhook = TradingViewWebhook(handler, port=80)
        webhook.run()
    else:
        print("Failed to connect to MT5")
