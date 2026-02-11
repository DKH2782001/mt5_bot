"""
Module Advanced TradingView Webhook với authentication, logging, và retry
"""
from flask import Flask, request, jsonify
from datetime import datetime
import json
import os
import time
from functools import wraps

class AdvancedTradingViewWebhook:
    def __init__(self, mt5_handler, port=80, api_key=None, enable_logging=True):
        """
        Khởi tạo Advanced webhook server
        mt5_handler: instance của MT5Handler
        port: port để lắng nghe
        api_key: API key bảo vệ (tuỳ chọn)
        enable_logging: Bật logging chi tiết
        """
        self.mt5_handler = mt5_handler
        self.port = port
        self.api_key = api_key or os.getenv('WEBHOOK_API_KEY', None)
        self.enable_logging = enable_logging
        self.app = Flask(__name__)
        self.setup_routes()
        self.alert_history = []
        self.last_open_position_time = None  # Track thời điểm BUY/SELL cuối cùng
        self.settings = {
            "max_alerts_per_minute": 10,
            "retry_on_fail": True,
            "log_file": "webhook_alerts.log"
        }
    
    def _log(self, message, level="INFO"):
        """Ghi log"""
        if self.enable_logging:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            log_message = f"[{timestamp}] [{level}] {message}"
            print(log_message)
            
            # Ghi vào file
            try:
                with open(self.settings['log_file'], 'a', encoding='utf-8') as f:
                    f.write(log_message + "\n")
            except:
                pass
    
    def require_api_key(self, f):
        """Decorator: Yêu cầu API key"""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if self.api_key:
                token = request.headers.get('Authorization', '').replace('Bearer ', '')
                if not token or token != self.api_key:
                    self._log("Unauthorized API access attempt", "WARNING")
                    return jsonify({
                        "status": "error",
                        "message": "Unauthorized - Invalid API key"
                    }), 401
            return f(*args, **kwargs)
        return decorated_function
    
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
        
        @self.app.route('/alert', methods=['POST'])
        @self.require_api_key
        def receive_alert():
            """Nhận alert từ TradingView"""
            try:
                data = request.get_json()
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                self._log("="*60, "INFO")
                self._log(f"Alert received from {request.remote_addr}", "INFO")
                self._log("="*60, "INFO")
                self._log(f"Payload: {json.dumps(data, indent=2)}", "INFO")
                
                # Lưu vào lịch sử
                alert_record = {
                    "timestamp": timestamp,
                    "data": data,
                    "status": "received",
                    "source_ip": request.remote_addr
                }
                self.alert_history.append(alert_record)
                
                # Lấy action
                action = data.get('action', '').upper()
                
                if not action:
                    self._log("Missing 'action' field", "ERROR")
                    return jsonify({
                        "status": "error",
                        "message": "Missing 'action' field"
                    }), 400
                
                # Cập nhật thông số nếu có
                updates = {}
                if 'symbol' in data:
                    self.mt5_handler.symbol = data['symbol']
                    updates['symbol'] = data['symbol']
                if 'lot_size' in data:
                    self.mt5_handler.lot_size = float(data['lot_size'])
                    updates['lot_size'] = data['lot_size']
                if 'stop_loss' in data:
                    self.mt5_handler.stop_loss = float(data['stop_loss'])
                    updates['stop_loss'] = data['stop_loss']
                if 'take_profit' in data:
                    self.mt5_handler.take_profit = float(data['take_profit'])
                    updates['take_profit'] = data['take_profit']
                
                if updates:
                    self._log(f"Parameters updated: {updates}", "INFO")
                
                # Xử lý action
                if action == "BUY":
                    latest_trend = self.get_latest_trend()
                    if latest_trend == "TREND_SELL":
                        self._log("BUY ignored due to TREND_SELL", "INFO")
                        self.alert_history[-1]["status"] = "skipped"
                        return jsonify({
                            "status": "info",
                            "message": "BUY ignored due to TREND_SELL",
                            "trend": latest_trend,
                            "timestamp": timestamp
                        }), 200
                    price = data.get('price', None)
                    self._log(f"Processing BUY order for {self.mt5_handler.symbol}", "INFO")
                    if self.mt5_handler.open_position("BUY", price):
                        self.last_open_position_time = time.time()  # Track thời điểm BUY
                        self.alert_history[-1]["status"] = "executed"
                        self._log("BUY order executed successfully", "INFO")
                        return jsonify({
                            "status": "success",
                            "message": "Buy order executed",
                            "timestamp": timestamp,
                            "symbol": self.mt5_handler.symbol
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        self._log("BUY order execution failed", "ERROR")
                        return jsonify({
                            "status": "error",
                            "message": "Buy order failed"
                        }), 400
                
                elif action == "SELL":
                    latest_trend = self.get_latest_trend()
                    if latest_trend == "TREND_BUY":
                        self._log("SELL ignored due to TREND_BUY", "INFO")
                        self.alert_history[-1]["status"] = "skipped"
                        return jsonify({
                            "status": "info",
                            "message": "SELL ignored due to TREND_BUY",
                            "trend": latest_trend,
                            "timestamp": timestamp
                        }), 200
                    price = data.get('price', None)
                    self._log(f"Processing SELL order for {self.mt5_handler.symbol}", "INFO")
                    if self.mt5_handler.open_position("SELL", price):
                        self.last_open_position_time = time.time()  # Track thời điểm SELL
                        self.alert_history[-1]["status"] = "executed"
                        self._log("SELL order executed successfully", "INFO")
                        return jsonify({
                            "status": "success",
                            "message": "Sell order executed",
                            "timestamp": timestamp,
                            "symbol": self.mt5_handler.symbol
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        self._log("SELL order execution failed", "ERROR")
                        return jsonify({
                            "status": "error",
                            "message": "Sell order failed"
                        }), 400
                
                elif action in ("CLOSE BUY", "CLOSE SELL", "TREND_BUY", "TREND_SELL"):
                    is_trend = action.startswith("TREND_")
                    if is_trend:
                        close_side = "SELL" if action == "TREND_BUY" else "BUY"
                    else:
                        close_side = "BUY" if action == "CLOSE BUY" else "SELL"

                    # Kiểm tra xem có BUY/SELL vừa được thực hiện trong 10 giây không
                    if self.last_open_position_time is not None:
                        time_diff = time.time() - self.last_open_position_time
                        if time_diff < 10:  # Nếu < 10 giây, bỏ qua CLOSE
                            self._log("="*60, "INFO")
                            self._log(f"[SKIP] {action} alert ignored", "INFO")
                            self._log("="*60, "INFO")
                            self._log(f"Reason: BUY/SELL vừa được thực hiện {time_diff:.2f}s trước", "INFO")
                            self._log("Giữ nguyên lệnh BUY/SELL hiện tại", "INFO")
                            self.alert_history[-1]["status"] = "skipped"
                            return jsonify({
                                "status": "info",
                                "message": f"{action} alert skipped - keeping open position",
                                "reason": f"BUY/SELL executed {time_diff:.2f}s ago",
                                "timestamp": timestamp
                            }), 200

                    # Thực hiện CLOSE theo loại nếu không có BUY/SELL gần đây
                    self._log(f"Processing {action} for {self.mt5_handler.symbol}", "INFO")
                    close_ok = self.mt5_handler.close_positions_by_type(close_side)
                    extra_action = None

                    if is_trend:
                        previous_action = None
                        for alert in reversed(self.alert_history[:-1]):
                            previous_action = alert.get('data', {}).get('action', '').upper()
                            if previous_action:
                                break

                        if previous_action in ("CLOSE BUY", "CLOSE SELL"):
                            self._log(
                                f"Skip extra trade after {action} because previous payload was {previous_action}",
                                "INFO"
                            )
                        else:
                            latest_trade_action = self.get_latest_trade_action()
                            if action == "TREND_SELL" and latest_trade_action == "SELL":
                                extra_action = "SELL"
                            elif action == "TREND_BUY" and latest_trade_action == "BUY":
                                extra_action = "BUY"

                            if extra_action:
                                self._log(f"Opening extra {extra_action} after {action} close", "INFO")
                                if not self.mt5_handler.open_position(extra_action, None):
                                    self.alert_history[-1]["status"] = "failed"
                                    self._log(f"Extra {extra_action} after {action} failed", "ERROR")
                                    return jsonify({
                                        "status": "error",
                                        "message": f"{action} close attempted but {extra_action} order failed"
                                    }), 400

                    self.alert_history[-1]["status"] = "executed"
                    self._log(f"{action} executed successfully", "INFO")
                    return jsonify({
                        "status": "success",
                        "message": f"{action} executed",
                        "timestamp": timestamp,
                        "symbol": self.mt5_handler.symbol,
                        "close_executed": bool(close_ok),
                        "extra_action": extra_action
                    }), 200

                elif action == "CLOSE":
                    # Kiểm tra xem có BUY/SELL vừa được thực hiện trong 10 giây không
                    if self.last_open_position_time is not None:
                        time_diff = time.time() - self.last_open_position_time
                        if time_diff < 10:  # Nếu < 10 giây, bỏ qua CLOSE
                            self._log("="*60, "INFO")
                            self._log("[SKIP] CLOSE alert ignored", "INFO")
                            self._log("="*60, "INFO")
                            self._log(f"Reason: BUY/SELL vừa được thực hiện {time_diff:.2f}s trước", "INFO")
                            self._log("Giữ nguyên lệnh BUY/SELL hiện tại", "INFO")
                            self.alert_history[-1]["status"] = "skipped"
                            return jsonify({
                                "status": "info",
                                "message": "CLOSE alert skipped - keeping open position",
                                "reason": f"BUY/SELL executed {time_diff:.2f}s ago",
                                "timestamp": timestamp
                            }), 200

                    # Thực hiện CLOSE nếu không có BUY/SELL gần đây
                    position_id = data.get('position_id', None)
                    self._log(f"Processing CLOSE for position {position_id}", "INFO")
                    if self.mt5_handler.close_position(position_id):
                        self.alert_history[-1]["status"] = "executed"
                        self._log("Position closed successfully", "INFO")
                        return jsonify({
                            "status": "success",
                            "message": "Position closed",
                            "timestamp": timestamp
                        }), 200
                    else:
                        self.alert_history[-1]["status"] = "failed"
                        self._log("Position close failed", "ERROR")
                        return jsonify({
                            "status": "error",
                            "message": "Close position failed"
                        }), 400

                elif action == "TREND_PRICE":
                    # Lấy trend gần nhất từ lịch sử
                    latest_trend = self.get_latest_trend()

                    if not latest_trend:
                        self._log("No trend found in alert history", "ERROR")
                        self.alert_history[-1]["status"] = "failed"
                        return jsonify({
                            "status": "error",
                            "message": "No trend found in history"
                        }), 400

                    self._log(f"Processing TREND_PRICE based on latest trend: {latest_trend}", "INFO")
                    trade_action = "BUY" if latest_trend == "TREND_BUY" else "SELL"

                    # Mở 2 lệnh liên tục
                    success_count = 0
                    for i in range(2):
                        self._log(f"Opening {trade_action} position {i+1}/2", "INFO")
                        if self.mt5_handler.open_position(trade_action, None):
                            self.last_open_position_time = time.time()
                            success_count += 1
                            self._log(f"{trade_action} position {i+1} opened successfully", "INFO")
                            time.sleep(1)  # Chờ 1 giây giữa các lệnh
                        else:
                            self._log(f"{trade_action} position {i+1} failed", "ERROR")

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
                    self._log(f"Invalid action: {action}", "ERROR")
                    self.alert_history[-1]["status"] = "invalid"
                    return jsonify({
                        "status": "error",
                        "message": f"Invalid action: {action}"
                    }), 400
            
            except Exception as e:
                self._log(f"Error processing alert: {str(e)}", "ERROR")
                self.alert_history.append({
                    "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    "data": request.get_json() if request.is_json else None,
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
                "open_positions": len(positions) if positions else 0,
                "account": account_info,
                "settings": self.settings
            }), 200
        
        @self.app.route('/positions', methods=['GET'])
        def get_positions():
            """Lấy danh sách vị trí mở"""
            positions = self.mt5_handler.get_positions()
            return jsonify({
                "positions": positions if positions else [],
                "count": len(positions) if positions else 0
            }), 200
        
        @self.app.route('/history', methods=['GET'])
        def get_history():
            """Lấy lịch sử alert"""
            limit = request.args.get('limit', 50, type=int)
            status_filter = request.args.get('status', None)
            
            history = self.alert_history[-limit:]
            
            if status_filter:
                history = [h for h in history if h.get('status') == status_filter]
            
            return jsonify({
                "history": history,
                "total": len(self.alert_history),
                "returned": len(history)
            }), 200
        
        @self.app.route('/stats', methods=['GET'])
        def get_stats():
            """Thống kê alerts"""
            total = len(self.alert_history)
            executed = len([h for h in self.alert_history if h.get('status') == 'executed'])
            failed = len([h for h in self.alert_history if h.get('status') == 'failed'])
            
            return jsonify({
                "total_alerts": total,
                "executed": executed,
                "failed": failed,
                "pending": total - executed - failed,
                "success_rate": f"{(executed/total*100):.1f}%" if total > 0 else "0%"
            }), 200
        
        @self.app.route('/health', methods=['GET'])
        def health_check():
            """Health check endpoint"""
            return jsonify({
                "status": "healthy",
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "connected": self.mt5_handler.is_connected
            }), 200
        
        @self.app.route('/', methods=['GET'])
        def index():
            """Trang chủ"""
            return jsonify({
                "name": "Advanced TradingView MT5 Alert Bot",
                "version": "2.0",
                "authenticated": bool(self.api_key),
                "endpoints": {
                    "POST /alert": "Nhận alert từ TradingView (yêu cầu API key nếu bật)",
                    "GET /status": "Kiểm tra trạng thái bot",
                    "GET /positions": "Lấy danh sách vị trí mở",
                    "GET /history": "Lấy lịch sử alert (?limit=50&status=executed)",
                    "GET /stats": "Thống kê alerts",
                    "GET /health": "Health check"
                }
            }), 200
        
        # Error handlers
        @self.app.errorhandler(404)
        def not_found(error):
            return jsonify({"error": "Endpoint not found"}), 404
        
        @self.app.errorhandler(500)
        def internal_error(error):
            self._log(f"Internal server error: {str(error)}", "ERROR")
            return jsonify({"error": "Internal server error"}), 500
    
    def run(self):
        """Chạy webhook server"""
        self._log("="*60, "INFO")
        self._log("🚀 Advanced TradingView Webhook Server", "INFO")
        self._log("="*60, "INFO")
        self._log(f"Server running on http://0.0.0.0:{self.port}", "INFO")
        self._log(f"Public URL: http://your-public-ip:{self.port}/alert", "INFO")
        
        if self.api_key:
            self._log(f"⚠️  API Authentication: ENABLED", "INFO")
            self._log(f"   Include header: Authorization: Bearer {self.api_key}", "INFO")
        else:
            self._log("⚠️  API Authentication: DISABLED (Not recommended for production)", "WARNING")
        
        self._log("\nEndpoints:", "INFO")
        self._log("  POST /alert   - Nhận alert", "INFO")
        self._log("  GET  /status  - Trạng thái", "INFO")
        self._log("  GET  /positions - Vị trí mở", "INFO")
        self._log("  GET  /history   - Lịch sử alert", "INFO")
        self._log("  GET  /stats     - Thống kê", "INFO")
        self._log("  GET  /health    - Health check", "INFO")
        self._log("="*60, "INFO")
        
        self.app.run(host='0.0.0.0', port=self.port, debug=False)
