# 🤖 TradingView to MT5 Trading Bot - Modular Project

## 📁 Project Structure (Cấu trúc dự án)

```
c:\CODE\
├── main.py                      # ⭐ File khởi động chính
├── mt5_handler.py               # 📡 Module xử lý MT5
├── tradingview_webhook.py       # 🌐 Module Webhook TradingView
├── test_mt5_connection.py       # ✅ Test kết nối MT5
├── test_webhook_server.py       # ✅ Test webhook server
├── test_webhook_client.py       # ✅ Test webhook client
├── requirements.txt             # 📦 Dependencies
├── README.md                    # 📖 File này
└── SETUP_GUIDE.md              # 📋 Hướng dẫn chi tiết
```

## 🚀 Cách sử dụng

### 1️⃣ Cài đặt Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Chọn cách chạy:

#### **Cách 1: Chạy toàn bộ Bot**
```bash
python main.py
```

#### **Cách 2: Test riêng từng module**

**A. Test kết nối MT5:**
```bash
python test_mt5_connection.py
```
✅ Kiểm tra:
- Kết nối MT5
- Thông tin account
- Thông tin symbol
- Danh sách vị trí mở

**B. Test Webhook Server:**
```bash
python test_webhook_server.py
```
📍 Server chạy trên `http://localhost:5000`

**C. Test Webhook Client (terminal khác):**
```bash
python test_webhook_client.py
```
✅ Test tất cả endpoint:
- Health check
- Status
- Positions
- BUY/SELL/CLOSE alerts
- Alert history

## 📡 Module Details

### 1. **mt5_handler.py** - MT5 Handler
Xử lý tất cả tương tác với MT5:

```python
from mt5_handler import MT5Handler

handler = MT5Handler(
    symbol="EURUSD",
    lot_size=0.1,
    stop_loss=100,
    take_profit=200
)

# Kết nối
handler.connect()

# Mở vị trí
handler.open_position("BUY")
handler.open_position("SELL")

# Đóng vị trí
handler.close_position()

# Lấy thông tin
account = handler.get_account_info()
positions = handler.get_positions()
symbol = handler.get_symbol_info()

# Ngắt kết nối
handler.disconnect()
```

### 2. **tradingview_webhook.py** - Webhook Handler
Xử lý alert từ TradingView:

```python
from tradingview_webhook import TradingViewWebhook
from mt5_handler import MT5Handler

handler = MT5Handler()
handler.connect()

webhook = TradingViewWebhook(handler, port=5000)
webhook.run()
```

### 3. **main.py** - Main Application
Tích hợp tất cả:

```python
from main import main
main()  # Chạy toàn bộ ứng dụng
```

## 🌐 API Endpoints

| Method | Endpoint | Mô tả |
|--------|----------|-------|
| POST | `/alert` | Nhận alert từ TradingView |
| GET | `/status` | Kiểm tra trạng thái bot |
| GET | `/positions` | Lấy danh sách vị trí mở |
| GET | `/history` | Lấy lịch sử alert |
| GET | `/health` | Health check |

### 📨 POST /alert - Alert Format

**BUY Alert:**
```json
{
  "action": "BUY",
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

**SELL Alert:**
```json
{
  "action": "SELL",
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

**CLOSE Alert:**
```json
{
  "action": "CLOSE"
}
```

### 📊 GET /status - Response Example
```json
{
  "status": "running",
  "connected": true,
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200,
  "open_positions": 2,
  "account": {
    "balance": 10000,
    "equity": 10150,
    "profit": 150,
    "free_margin": 8950
  }
}
```

## 🔧 Cấu hình TradingView

1. **Tạo Alert:**
   - TradingView → Alert → Create Alert
   - Chọn Webhook URL

2. **Webhook URL:**
   ```
   http://your-public-ip:5000/alert
   ```

3. **Message:**
   ```json
   {"action": "BUY", "symbol": "EURUSD", "lot_size": 0.1}
   ```

## 📝 Command Test

### Test Health:
```bash
curl http://localhost:5000/health
```

### Test Status:
```bash
curl http://localhost:5000/status
```

### Send BUY Alert:
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action": "BUY", "symbol": "EURUSD"}'
```

### Send SELL Alert:
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action": "SELL", "symbol": "EURUSD"}'
```

### Send CLOSE Alert:
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action": "CLOSE"}'
```

## ⚠️ Lưu ý quan trọng

- ✅ MT5 Terminal phải mở trước khi chạy bot
- ✅ Account phải đã đăng nhập
- ✅ Test với lot_size nhỏ trước
- ✅ Luôn thiết lập Stop Loss và Take Profit
- ✅ Giữ máy chạy liên tục hoặc dùng VPS
- ⚠️ Kiểm tra symbol đúng trước khi gửi alert

## 🐛 Troubleshooting

### MT5 Connection Failed:
```
❌ MT5 initialization failed
```
**Giải pháp:**
1. Kiểm tra MT5 Terminal đang mở
2. Kiểm tra account đã đăng nhập
3. Cài đặt lại MetaTrader5 library:
   ```bash
   pip install --upgrade MetaTrader5
   ```

### Port Already in Use:
```
Address already in use
```
**Giải pháp:**
1. Thay đổi port trong `main.py`:
   ```python
   CONFIG = {"webhook_port": 5001}  # Đổi thành port khác
   ```
2. Hoặc tắt process cũ:
   ```bash
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F
   ```

### Alert Not Working:
1. Kiểm tra webhook server đang chạy
2. Kiểm tra URL đúng
3. Kiểm tra JSON format
4. Xem log: `http://localhost:5000/history`

## 📚 File References

- [mt5_handler.py](mt5_handler.py) - Module MT5
- [tradingview_webhook.py](tradingview_webhook.py) - Module Webhook
- [main.py](main.py) - Main Application
- [test_mt5_connection.py](test_mt5_connection.py) - Test MT5
- [test_webhook_server.py](test_webhook_server.py) - Test Server
- [test_webhook_client.py](test_webhook_client.py) - Test Client
- [requirements.txt](requirements.txt) - Dependencies

## 📞 Support

Nếu có vấn đề:
1. Kiểm tra log output
2. Test từng module riêng
3. Kiểm tra kết nối mạng
4. Xem lịch sử alert: `curl http://localhost:5000/history`

---

**Version:** 1.0  
**Last Update:** 2024
