# ⚡ QUICK START - Hướng Dẫn Nhanh

## 🚀 Bắt Đầu Trong 5 Phút

### Bước 1: Chạy Bot (30 giây)
```bash
# Mở PowerShell
python main.py
```

Output sẽ hiển thị:
```
✅ Connected to MT5
🌐 Webhook URL for TradingView:
   Local (Debug):  http://localhost:5000/alert
   Local Network:  http://192.168.1.100:5000/alert
   
   📝 For TradingView Alert:
      1. Get your PUBLIC IP: https://www.whatismyipaddress.com/
      2. Use URL: http://YOUR_PUBLIC_IP:5000/alert
      3. Configure Port Forwarding in Router (Port 5000)
```

### Bước 2: Lấy Public IP (1 phút)
```
1. Truy cập: https://www.whatismyipaddress.com/
2. Ghi nhớ số IP (ví dụ: 203.0.113.45)
3. Webhook URL = http://203.0.113.45:5000/alert
```

### Bước 3: Ngrok Setup - CÁCH NHANH NHẤT! ⭐ (2 phút)

**Thay vì setup port forwarding phức tạp, dùng Ngrok:**

```bash
# 1. Download ngrok từ https://ngrok.com/download
# 2. Chạy trong terminal mới:
ngrok http 80

# Output sẽ là:
# Forwarding    https://xxxx-xxx-xxx.ngrok.io -> http://localhost:80
```

**Lấy URL từ ngrok:** `https://xxxx-xxx-xxx.ngrok.io/alert`

✅ Xong! Không cần setup router nữa

---

### Bước 4: Port Forwarding - CÁCH THỦ CÔNG (3-5 phút)

Nếu không muốn dùng ngrok, setup port forwarding:

**Trong Router Settings:**
- Forward Port 80 → Local IP:80
- Protocol: TCP
- Webhook URL: `http://YOUR_PUBLIC_IP:80/alert`

---

### Bước 5: Setup TradingView Alert (1-2 phút)

**Mở TradingView biểu đồ XAUUSD:**

1. **Nhấn Alert (chuông)** → **Create Alert**

2. **Condition:**
   - Chọn indicator (ví dụ: Moving Average)
   - Thiết lập điều kiện

3. **Notifications Tab:**
   - ✅ Webhook URL
   - Nhập: `https://xxxx-xxx-xxx.ngrok.io/alert`
   
   (Hoặc nếu dùng port forwarding: `http://YOUR_PUBLIC_IP:80/alert`)

4. **Message Tab:**
   Copy & Paste một trong các lệnh dưới đây:

#### 📈 BUY Signal:
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 1000,
  "take_profit": 2000
}
```

#### 📉 SELL Signal:
```json
{
  "action": "SELL",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 1000,
  "take_profit": 2000
}
```

#### 🔄 TREND Actions:
```json
{
  "action": "TREND_BUY"
}
```
Đóng tất cả SELL positions

```json
{
  "action": "TREND_SELL"
}
```
Đóng tất cả BUY positions

```json
{
  "action": "TREND_PRICE"
}
```
Mở 2 lệnh liên tục theo trend gần nhất

5. **Chọn "Once per bar close"** (quan trọng!)
6. Click **Create**

---

## ✅ Kiểm Tra Hoạt Động

### Test Local (trên máy):
```bash
# Terminal mới, chạy test
python test_webhook_alert.py
```

### Test Từ TradingView:
1. Trigger alert trong TradingView
2. Xem MT5 - lệnh có được mở không?
3. Kiểm tra console bot - nhận alert chưa?

---

## 🔧 Cấu Hình Nâng Cao

### Thay Đổi Symbol (trong `main.py`):
```python
CONFIG = {
    "symbol": "EURUSD",        # Thay đổi symbol
    "lot_size": 0.5,           # Thay đổi lot size
    "stop_loss": 150,
    "take_profit": 300,
}
```

### Thay Đổi Port (nếu 5000 bị dùng):
```python
"webhook_port": 8080    # Dùng port khác
```
Khi đó URL = `http://YOUR_PUBLIC_IP:8080/alert`

---

## 📊 API Endpoints

| Endpoint | Mục Đích | Ví Dụ |
|----------|----------|-------|
| `POST /alert` | Nhận alert từ TradingView | `curl -X POST http://localhost:5000/alert -H "Content-Type: application/json" -d '{"action":"BUY"}'` |
| `GET /status` | Kiểm tra trạng thái | `curl http://localhost:5000/status` |
| `GET /positions` | Xem vị trí mở | `curl http://localhost:5000/positions` |
| `GET /history` | Lịch sử alert | `curl http://localhost:5000/history?limit=10` |
| `GET /health` | Health check | `curl http://localhost:5000/health` |

---

## ⚠️ Troubleshooting

| Lỗi | Giải Pháp |
|-----|----------|
| ❌ Cannot connect to webhook | 1. Kiểm tra bot chạy chưa<br>2. Kiểm tra port forwarding<br>3. Kiểm tra firewall |
| ❌ Alert nhận được nhưng không thực hiện | 1. Kiểm tra format JSON<br>2. Kiểm tra MT5 có login không<br>3. Kiểm tra margin có đủ không |
| ❌ MT5 connection failed | 1. Mở MT5 Terminal<br>2. Login vào account<br>3. Kiểm tra login trong `mt5_handler.py` |
| ❌ Port 5000 bị dùng | Thay port thành 8080 hoặc khác trong CONFIG |

---

## 📝 JSON Message Reference

### Format Cơ Bản:
```json
{
  "action": "BUY|SELL|CLOSE",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### Thay Đổi SL/TP:
```json
{
  "action": "BUY",
  "symbol": "EURUSD",
  "lot_size": 0.5,
  "stop_loss": 150,      // 150 pips
  "take_profit": 300     // 300 pips
}
```

### Đóng Position:
```json
{
  "action": "CLOSE"
}
```

---

## 💡 Tips & Tricks

1. **Test trước**: Dùng Test Webhook Alert trước khi live
2. **Demo account trước**: Test với Demo trước Real
3. **Monitor 24/7**: Dùng VPS nếu trading đêm
4. **Alert thường xuyên**: Thiết lập "Once per bar close"
5. **Ghi log**: Bot tự động lưu lịch sử alert

---

## 🔐 Bảo Mật

- ✅ Chỉ test trên Demo trước
- ✅ Đặt lot size thấp
- ✅ Đặt SL/TP hợp lý
- ✅ Giám sát thường xuyên
- ⚠️ Không chia sẻ Public IP công khai
- ⚠️ Nên thêm authentication (tuỳ chỉnh code)

---

## 📞 Files Quan Trọng

- `main.py` - Khởi động bot
- `mt5_handler.py` - Xử lý MT5
- `tradingview_webhook.py` - Nhận alert
- `test_webhook_alert.py` - Test webhook
- `TRADINGVIEW_SETUP.md` - Hướng dẫn chi tiết

---

## 🎯 Next Steps

1. ✅ Chạy `python main.py`
2. ✅ Lấy Public IP
3. ✅ Setup Router Port Forwarding
4. ✅ Setup TradingView Alert
5. ✅ Test local với `test_webhook_alert.py`
6. ✅ Trigger alert test từ TradingView
7. ✅ Kiểm tra MT5 - order có được mở không?
8. ✅ Go live!

---

**Chúc bạn thành công! 🚀**

**Cần giúp? Kiểm tra `TRADINGVIEW_SETUP.md` để hướng dẫn chi tiết.**
