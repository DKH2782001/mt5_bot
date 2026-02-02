# ✨ HỌC VỀ ALERT TradingView → MT5

## 🎯 Bạn Đang Có Gì?

Bạn có hệ thống **TradingView Alert Trading Bot** hoàn chỉnh giúp bạn:

### ✅ Tính Năng Chính
- 📊 Nhận alert từ TradingView
- 🤖 Tự động trading trên MT5 (BUY/SELL/CLOSE)
- 📈 Quản lý Stop Loss & Take Profit
- 📱 Monitor real-time qua dashboard
- 🧪 Test & debug dễ dàng
- 📝 Logging tất cả giao dịch

---

## 🚀 Cách Bắt Đầu (3 Bước Đơn Giản)

### Bước 1: Chạy Bot (1 phút)
```bash
python main.py
```

### Bước 2: Setup TradingView Alert (5 phút)
```
Webhook URL: http://YOUR_PUBLIC_IP:5000/alert

Message (BUY Example):
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### Bước 3: Test (1 phút)
```bash
python test_webhook_alert.py
```

---

## 📚 Tài Liệu - Đọc Theo Thứ Tự Này

1. **START_HERE.md** (2 min)
   → Overview nhanh

2. **QUICK_START.md** (5 min)
   → Setup chi tiết

3. **TRADINGVIEW_ALERT_SETUP.md** (10 min)
   → Setup TradingView từng bước

4. **README_COMPLETE.md** (30 min)
   → Tài liệu hoàn chỉnh, advanced tips

---

## 🎯 Chọn Công Việc Của Bạn

### 🔰 "Tôi muốn chạy bot ngay"
```bash
# 1. Chạy bot
python main.py

# 2. Tìm Public IP
Truy cập: https://www.whatismyipaddress.com/

# 3. Mở Port 5000 trong Router (Port Forwarding)

# 4. Create TradingView Alert
Webhook URL: http://YOUR_PUBLIC_IP:5000/alert
Message: Copy từ QUICK_START.md

# 5. Test
python test_webhook_alert.py
```

### 📱 "Tôi cần hướng dẫn chi tiết"
```
Read: TRADINGVIEW_ALERT_SETUP.md
(có hướng dẫn step-by-step từng bước)
```

### 💻 "Tôi muốn hiểu toàn bộ hệ thống"
```
Read: README_COMPLETE.md
(tài liệu hoàn chỉnh, ~30 min)
```

### 🔧 "Tôi muốn advanced setup"
```
1. Read: README_COMPLETE.md (Advanced section)
2. Use: advanced_webhook.py
3. Config: .env file
4. Deploy: VPS hoặc custom server
```

---

## 🔌 Công Việc Mà Bot Có Thể Làm

### Gửi Alert Từ TradingView
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```
↓
**Bot nhận & thực hiện order BUY trên MT5**

### Gửi Alert Bán
```json
{
  "action": "SELL",
  "symbol": "EURUSD",
  "lot_size": 0.5,
  "stop_loss": 150,
  "take_profit": 300
}
```
↓
**Bot nhận & thực hiện order SELL trên MT5**

### Đóng Vị Trí
```json
{
  "action": "CLOSE"
}
```
↓
**Bot đóng vị trí mở cuối cùng**

---

## 📊 API Endpoints Có Thể Dùng

| Endpoint | Dùng Để | Ví Dụ |
|----------|---------|-------|
| `POST /alert` | Gửi alert | `curl -X POST http://localhost:5000/alert -d '{...}'` |
| `GET /status` | Kiểm tra bot | `curl http://localhost:5000/status` |
| `GET /positions` | Xem vị trí | `curl http://localhost:5000/positions` |
| `GET /history?limit=10` | Xem lịch sử | `curl http://localhost:5000/history?limit=10` |
| `GET /stats` | Xem thống kê | `curl http://localhost:5000/stats` |
| `GET /health` | Health check | `curl http://localhost:5000/health` |

---

## 🧪 Tools Để Test & Monitor

### 1. Test Webhook (Interactive)
```bash
python test_webhook_alert.py
# Menu để:
# 1 - Test connection
# 2 - Get status
# 3 - Test BUY
# 4 - Test SELL
# 5 - Test CLOSE
# 6 - View history
```

### 2. Dashboard Monitor (Live)
```bash
python dashboard.py
# Hiển thị:
# - Bot status
# - Account info
# - Recent alerts
# - Success rate
# Auto-refresh mỗi 5 giây
```

### 3. Command Line Checks
```bash
# Status
curl http://localhost:5000/status

# History
curl http://localhost:5000/history?limit=10

# Stats
curl http://localhost:5000/stats
```

---

## ⚙️ Cấu Hình Cơ Bản

### File Config: `.env.example`
```
BOT_SYMBOL=XAUUSD
BOT_LOT_SIZE=0.1
BOT_STOP_LOSS=100
BOT_TAKE_PROFIT=200
WEBHOOK_PORT=5000
WEBHOOK_API_KEY=         # Optional
ENABLE_LOGGING=true
```

**Copy `.env.example` → `.env` để sử dụng**

### Thay Đổi Settings trong `main.py`
```python
CONFIG = {
    "symbol": "EURUSD",      # Thay đổi symbol
    "lot_size": 0.5,         # Thay đổi lot size
    "stop_loss": 150,        # Thay đổi SL
    "take_profit": 300,      # Thay đổi TP
    "webhook_port": 5000     # Thay đổi port
}
```

---

## 📋 Yêu Cầu Chuẩn Bị

✅ **Trước khi chạy:**
- MT5 Terminal phải chạy & login
- Python & packages (pip install -r requirements.txt)
- TradingView Account
- Public IP (từ whatismyipaddress.com)
- Port 5000 mở trong Router (Port Forwarding)
- Firewall cho phép Python

---

## 🐛 Troubleshooting Nhanh

| Vấn Đề | Giải Pháp |
|--------|----------|
| Cannot connect | Chạy `python main.py` trước |
| Webhook not accessible | Kiểm tra public IP & port forwarding |
| Alert received but no order | Kiểm tra JSON format, margin đủ không |
| MT5 connection fail | Mở MT5 terminal, login account |
| Multiple same alerts | Chọn "Once per bar close" trong TradingView |

**Xem chi tiết:** TRADINGVIEW_SETUP.md → Troubleshooting section

---

## 📁 Files Quan Trọng Nhất

```
main.py                    ← Run this
test_webhook_alert.py      ← Test with this
dashboard.py               ← Monitor with this
mt5_handler.py            ← MT5 logic
tradingview_webhook.py    ← Webhook handler
```

---

## 🎓 Bước-Bước Setup Chi Tiết

### 1. Cài Đặt (2 min)
```bash
pip install -r requirements.txt
```

### 2. Chạy Bot (1 min)
```bash
python main.py
# Output sẽ hiển thị:
# ✅ Connected to MT5
# 🌐 Webhook URL: http://localhost:5000/alert
```

### 3. Lấy Public IP (1 min)
```
https://www.whatismyipaddress.com/
Ghi nhớ IP (ví dụ: 203.0.113.45)
```

### 4. Mở Port 5000 (5 min)
```
Router → Port Forwarding
5000 → Local PC IP:5000
```

### 5. Setup TradingView (5 min)
```
TradingView → Create Alert
Webhook URL: http://203.0.113.45:5000/alert
Message: Copy JSON format từ QUICK_START.md
```

### 6. Test (2 min)
```bash
python test_webhook_alert.py
Chọn option "3" để test BUY
```

### 7. Verify (1 min)
```
Kiểm tra MT5 - có order mới không?
Chạy: python dashboard.py - xem status
```

**Total: ~20 minutes**

---

## 🎯 Điều Bạn Cần Biết

### Webhook URL
```
Format: http://YOUR_PUBLIC_IP:5000/alert

Ví dụ:
http://203.0.113.45:5000/alert
```

### JSON Message Format
```json
{
  "action": "BUY|SELL|CLOSE",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### Port Forwarding
```
External Port: 5000
Internal Host: Your PC Local IP
Internal Port: 5000
```

---

## 💡 Pro Tips

1. **Start Small** - 1 alert, 1 symbol, demo account
2. **Test First** - Use test_webhook_alert.py
3. **Monitor Always** - Use dashboard.py
4. **Check Logs** - webhook_alerts.log has history
5. **Scale Gradually** - Add more after success

---

## 🚀 Command Reference

```bash
# Start bot
python main.py

# Test webhook
python test_webhook_alert.py

# Monitor dashboard
python dashboard.py

# Install packages
pip install -r requirements.txt

# Check status
curl http://localhost:5000/status

# View history
curl "http://localhost:5000/history?limit=10"
```

---

## 📞 Help Resources

| Cần Gì | Đọc File |
|--------|----------|
| Bắt đầu nhanh | START_HERE.md |
| Setup từng bước | QUICK_START.md |
| TradingView guide | TRADINGVIEW_ALERT_SETUP.md |
| Tài liệu đầy đủ | README_COMPLETE.md |
| Tóm tắt features | SETUP_SUMMARY.md |
| Navigation | INDEX.md |

---

## ✅ Checklist Trước Khi Go Live

- [ ] Bot chạy thành công
- [ ] Public IP lấy được
- [ ] Port 5000 mở
- [ ] TradingView alert created
- [ ] Test webhook locally ✅
- [ ] Test trigger alert
- [ ] Order được mở MT5
- [ ] Dashboard monitor hoạt động
- [ ] Logs được ghi lại
- [ ] Ready to go live!

---

## 📈 Tiếp Theo

1. **Read:** START_HERE.md (2 min)
2. **Install:** pip install -r requirements.txt (2 min)
3. **Run:** python main.py (1 min)
4. **Setup:** TradingView alert (5-10 min)
5. **Test:** python test_webhook_alert.py (2 min)
6. **Monitor:** python dashboard.py (ongoing)
7. **Go Live!** 🎉

---

**🎉 Congratulations! You have a complete TradingView Alert Trading Bot!**

**👉 Next: Read START_HERE.md to begin!**

---

*Created: 2024*
*Version: 2.0*
*Status: Ready to Use ✅*
