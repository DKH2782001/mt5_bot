# Hướng dẫn Setup Trading Bot với TradingView Alerts

## 1. Cài đặt Dependencies
```bash
pip install -r requirements.txt
```

## 2. Chạy Bot
```bash
python trading_bot_webhook.py
```

Bot sẽ khởi động server Flask trên port 5000 và chờ nhận alert từ TradingView.

## 3. Cấu hình TradingView Alert

### Step 1: Tạo Alert trong TradingView
1. Mở biểu đồ của bạn trên TradingView
2. Click vào "Alert" → "Create Alert"
3. Thiết lập điều kiện (VD: MA Crossover)
4. Trong phần "Notifications", chọn "Webhook URL"

### Step 2: Webhook URL Configuration
**URL**: `http://your-public-ip:5000/alert`

Để lấy public IP:
- Truy cập https://www.whatismyipaddress.com/
- Hoặc dùng dynamic DNS nếu IP thay đổi

### Step 3: Message Format
Trong TradingView alert message, nhập JSON format:

**Cho lệnh BUY:**
```json
{
  "action": "BUY",
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

**Cho lệnh SELL:**
```json
{
  "action": "SELL",
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

**Để đóng position:**
```json
{
  "action": "CLOSE"
}
```

## 4. API Endpoints

### POST /alert - Nhận alert
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action": "BUY", "symbol": "EURUSD", "lot_size": 0.1}'
```

### GET /status - Kiểm tra trạng thái
```bash
curl http://localhost:5000/status
```

Response:
```json
{
  "status": "running",
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200,
  "open_positions": 2
}
```

### GET /positions - Xem danh sách vị trí mở
```bash
curl http://localhost:5000/positions
```

Response:
```json
{
  "positions": [
    {
      "ticket": 123456,
      "symbol": "EURUSD",
      "type": "BUY",
      "volume": 0.1,
      "price_open": 1.0850,
      "profit": 25.50,
      "sl": 1.0750,
      "tp": 1.1050
    }
  ]
}
```

## 5. Cấu hình Firewall (nếu cần)
- Mở port 5000 trên firewall
- Cho phép Flask app qua Windows Defender

## 6. Chạy Bot liên tục
Sử dụng Windows Task Scheduler hoặc một công cụ như:
```bash
# Cài đặt nssm (Non-Sucking Service Manager)
# Rồi chạy:
nssm install MT5Bot python "c:\CODE\trading_bot_webhook.py"
nssm start MT5Bot
```

## 7. Log và Debugging
Bot sẽ in log vào console. Để lưu log vào file:
```bash
python trading_bot_webhook.py > bot_log.txt 2>&1
```

## Lưu ý quan trọng
- ✅ Kiểm tra MT5 terminal đang mở trước khi chạy bot
- ✅ Cấu hình symbol, lot_size, stop_loss, take_profit đúng
- ✅ Test alert với một vị trí nhỏ trước khi scale up
- ✅ Giữ máy chạy liên tục hoặc sử dụng VPS
- ⚠️ Luôn có plan quản lý rủi ro (Stop Loss, Take Profit)
