# 📚 TradingView to MT5 Alert Trading Bot - Tài Liệu Hoàn Chỉnh

## 🎯 Tổng Quan Hệ Thống

Đây là một hệ thống tự động trading kết nối **TradingView → Webhook → MT5** cho phép bạn:
- ✅ Tạo alert trên TradingView
- ✅ Gửi alert qua Webhook
- ✅ Tự động thực hiện lệnh trên MT5 (BUY/SELL)
- ✅ Quản lý Stop Loss & Take Profit
- ✅ Monitor và log tất cả giao dịch

---

## 📁 Cấu Trúc Project

```
mt5_bot/
├── main.py                          # 🚀 Entry point chính
├── mt5_handler.py                   # 📡 Module MT5
├── tradingview_webhook.py           # 🌐 Webhook handler cơ bản
├── advanced_webhook.py              # 🔒 Webhook advanced (auth, logging)
├── test_webhook_alert.py            # 🧪 Tool test webhook
├── dashboard.py                     # 📊 Dashboard monitor realtime
├── requirements.txt                 # 📦 Dependencies
├── .env.example                     # ⚙️ Config template
├── README.md                        # 📖 Original guide
├── QUICK_START.md                   # ⚡ Quick start (5 min)
├── TRADINGVIEW_SETUP.md             # 📊 Setup chi tiết
├── TRADINGVIEW_ALERT_SETUP.md       # 📱 TradingView alert guide
└── README_COMPLETE.md               # 📚 File này
```

---

## 🚀 Quick Start (5 Phút)

### 1. Cài Đặt Dependencies
```bash
pip install -r requirements.txt
```

### 2. Chạy Bot
```bash
python main.py
```

### 3. Setup TradingView Alert
- Webhook URL: `http://YOUR_PUBLIC_IP:5000/alert`
- Message: (xem hướng dẫn chi tiết)

### 4. Test
```bash
python test_webhook_alert.py
```

---

## 📋 Hướng Dẫn Chi Tiết

### Bước 1: Chuẩn Bị
1. **MT5 Terminal** - Phải chạy và login
2. **Public IP** - Lấy từ https://www.whatismyipaddress.com/
3. **Port Forwarding** - Mở Port 5000 trong Router
4. **TradingView Account** - Free hoặc Pro

### Bước 2: Chạy Bot
```bash
python main.py
```

Bot sẽ hiển thị:
```
✅ Connected to MT5
🌐 Webhook URL:
   http://YOUR_PUBLIC_IP:5000/alert
```

### Bước 3: Setup TradingView Alert
1. Mở biểu đồ XAUUSD (hoặc symbol khác)
2. Tạo Alert (Alert → Create Alert)
3. Chọn Webhook URL
4. Nhập: `http://YOUR_PUBLIC_IP:5000/alert`
5. Message JSON (xem bên dưới)
6. Chọn "Once per bar close"
7. Click Create

### Bước 4: Test
```bash
python test_webhook_alert.py
# Chọn "1" để test connection
# Chọn "3" để test BUY alert
```

---

## 📝 JSON Message Format

### BUY Signal
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 10000,
  "take_profit": 20000
}
```

### SELL Signal
```json
{
  "action": "SELL",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 10000,
  "take_profit": 20000
}
```

---

## 🧠 Logic Xử Lý Alert (Chi Tiết)

### 1) Quy tắc theo Trend
- **TREND_BUY**: chỉ cho phép lệnh BUY (SELL sẽ bị bỏ qua)
- **TREND_SELL**: chỉ cho phép lệnh SELL (BUY sẽ bị bỏ qua)

### 2) Các Payload Hành Động

#### ✅ Mở lệnh theo trend
- `{"action": "BUY"}`
  - Nếu trend gần nhất là **TREND_SELL** → **BỎ QUA**
  - Nếu trend gần nhất là **TREND_BUY** hoặc chưa có trend → **MỞ BUY**

- `{"action": "SELL"}`
  - Nếu trend gần nhất là **TREND_BUY** → **BỎ QUA**
  - Nếu trend gần nhất là **TREND_SELL** hoặc chưa có trend → **MỞ SELL**

#### ✅ Đóng theo phía
- `{"action": "CLOSE BUY"}` → Đóng tất cả lệnh BUY
- `{"action": "CLOSE SELL"}` → Đóng tất cả lệnh SELL

#### ✅ Trend actions (đóng ngược trend + mở thêm 1 lệnh theo trend)
- `{"action": "TREND_BUY"}`
  - Đóng tất cả **SELL**
  - Mở thêm **1 lệnh BUY**

- `{"action": "TREND_SELL"}`
  - Đóng tất cả **BUY**
  - Mở thêm **1 lệnh SELL**

#### ✅ TREND_PRICE (mở 2 lệnh theo trend gần nhất)
- `{"action": "TREND_PRICE"}`
  - Lấy trend gần nhất trong lịch sử alert
  - Nếu là **TREND_BUY** → mở **2 lệnh BUY**
  - Nếu là **TREND_SELL** → mở **2 lệnh SELL**

### 3) Giới hạn số lệnh
- **Tối đa 2 lệnh mở cùng lúc** cho mỗi symbol
- Nếu đã có 2 lệnh, hệ thống sẽ từ chối mở thêm

### 4) Lưu ý quan trọng
- Trend được lấy từ **alert gần nhất** có action `TREND_BUY` hoặc `TREND_SELL`
- Các lệnh có thể bị **skip** nếu không cùng chiều trend
- Tất cả quyết định đều được log trong webhook

### CLOSE Position
```json
{
  "action": "CLOSE"
}
```

---

## 🔌 API Endpoints

| Endpoint | Method | Mục Đích | Response |
|----------|--------|----------|----------|
| `/alert` | POST | Nhận alert | `{"status":"success"}` |
| `/status` | GET | Trạng thái bot | Account info, positions |
| `/positions` | GET | Danh sách vị trí | Mảng positions |
| `/history` | GET | Lịch sử alert | Array alerts (limit=50) |
| `/stats` | GET | Thống kê | Executed/Failed/Success rate |
| `/health` | GET | Health check | `{"status":"healthy"}` |

### Ví Dụ API Call:

```bash
# Test connection
curl http://localhost:5000/health

# Get status
curl http://localhost:5000/status

# Get history
curl http://localhost:5000/history?limit=10

# Get statistics
curl http://localhost:5000/stats
```

---

## 🛠️ Cấu Hình Nâng Cao

### Thay Đổi Default Settings

**Sửa trong `main.py`:**
```python
CONFIG = {
    "symbol": "EURUSD",          # Symbol
    "lot_size": 0.5,             # Lot size
    "stop_loss": 150,            # SL pips
    "take_profit": 300,          # TP pips
    "webhook_port": 5000         # Port
}
```

### Thêm API Key Authentication

**Sử dụng `advanced_webhook.py`:**
```python
from advanced_webhook import AdvancedTradingViewWebhook

handler = MT5Handler()
handler.connect()

# Với API key
webhook = AdvancedTradingViewWebhook(
    handler,
    port=5000,
    api_key="your-secret-key",
    enable_logging=True
)
webhook.run()
```

**TradingView Alert Header:**
```
Authorization: Bearer your-secret-key
```

### Sử dụng .env File

1. Copy `.env.example` → `.env`
2. Sửa giá trị
3. Code sẽ load từ .env

---

## 📊 Monitoring & Logging

### Dashboard Realtime
```bash
python dashboard.py
```

**Hiển thị:**
- Bot status
- Account info
- Recent alerts
- Statistics

### Command Line Monitoring
```bash
# Status
curl http://localhost:5000/status | python -m json.tool

# History
curl http://localhost:5000/history?limit=10 | python -m json.tool

# Stats
curl http://localhost:5000/stats | python -m json.tool
```

### Log Files
- `webhook_alerts.log` - Lịch sử tất cả alerts
- Console output - Real-time debug

---

## 🧪 Testing & Debugging

### Test 1: Connection
```bash
python test_webhook_alert.py
# Chọn option "1"
```

### Test 2: BUY Alert
```bash
python test_webhook_alert.py
# Chọn option "3"
```

### Test 3: Custom Alert
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{
    "action": "BUY",
    "symbol": "EURUSD",
    "lot_size": 0.1,
    "stop_loss": 100,
    "take_profit": 200
  }'
```

### Debug Console
- Bot prints mọi alert nhận được
- Xem output để debug lỗi
- Check `webhook_alerts.log` cho lịch sử

---

## ⚠️ Troubleshooting

| Vấn Đề | Nguyên Nhân | Giải Pháp |
|--------|-----------|----------|
| Cannot connect to webhook | Bot không chạy | Chạy `python main.py` |
| Webhook URL không valid | Public IP sai | Check https://whatismyipaddress.com/ |
| Port không accessible | Firewall/Router | Mở port 5000, check port forwarding |
| Alert nhận nhưng ko execute | Format JSON sai | Check message format |
| MT5 connection fail | Terminal đóng | Mở MT5, login account |
| No orders trên MT5 | Margin không đủ | Check account balance |
| Alerts trùng lặp | Settings alert sai | Chọn "Once per bar close" |

---

## 🔐 Security Best Practices

### Do's ✅
- [ ] Test trên Demo account trước
- [ ] Sử dụng API key (authentication)
- [ ] Mở port mặc định là 5000
- [ ] Kiểm tra firewall rules
- [ ] Giám sát 24/7 hoặc dùng VPS
- [ ] Log tất cả transactions
- [ ] Backup settings & keys

### Don'ts ❌
- [ ] Không chia sẻ public IP
- [ ] Không dùng weak lot size
- [ ] Không skip firewall
- [ ] Không test trực tiếp Real account
- [ ] Không để debug mode bật
- [ ] Không dùng default settings
- [ ] Không running bot trên shared server

---

## 📈 Performance & Optimization

### Latency
- Webhook → MT5: ~100-500ms
- TradingView → Webhook: ~1-2s
- Total: ~2-3 seconds

### Improvements
1. **VPS** - Đặt bot trên VPS gần data center
2. **Connection** - Dùng Ethernet, không WiFi
3. **Port** - Dùng port khác nếu 5000 congested
4. **Rate Limit** - Max 10 alerts/minute

---

## 🚀 Deployment (Production)

### Option 1: Local Machine
```bash
python main.py
```
✅ Simple | ❌ Máy phải bật 24/7

### Option 2: VPS (Recommended)
```bash
# SSH vào VPS
ssh user@vps-ip

# Setup bot
git clone your-repo
cd mt5_bot
pip install -r requirements.txt

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 main:app
```

### Option 3: Docker
```dockerfile
FROM python:3.11

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["python", "main.py"]
```

---

## 📞 Support & Resources

### Files Tham Khảo
- `QUICK_START.md` - Quick setup (5 min)
- `TRADINGVIEW_SETUP.md` - Chi tiết setup
- `TRADINGVIEW_ALERT_SETUP.md` - TradingView guide
- `README.md` - Original readme
- Source code - Comments trong code

### Troubleshooting
1. Check `webhook_alerts.log`
2. Run `test_webhook_alert.py`
3. Run `dashboard.py` để monitor
4. Check console output của bot

### Learning Resources
- YouTube: "TradingView Webhook MT5"
- Documentation: tradingview.com docs
- Flask docs: https://flask.palletsprojects.com/

---

## 🎓 Common Use Cases

### Case 1: Simple MA Crossover
```json
Alert BUY:  {"action":"BUY", "symbol":"XAUUSD", "lot_size":0.1}
Alert SELL: {"action":"SELL", "symbol":"XAUUSD", "lot_size":0.1}
```

### Case 2: RSI Divergence
```json
{"action":"BUY", "symbol":"EURUSD", "lot_size":0.5, "stop_loss":200, "take_profit":400}
```

### Case 3: Multi-Symbol Trading
```json
// Alert 1: Gold
{"action":"BUY", "symbol":"XAUUSD", "lot_size":0.1}

// Alert 2: Euro
{"action":"SELL", "symbol":"EURUSD", "lot_size":0.5}
```

---

## 📊 Monitoring Checklist

Daily:
- [ ] Bot đang chạy?
- [ ] MT5 login?
- [ ] Network stable?

Weekly:
- [ ] Review trades
- [ ] Check P&L
- [ ] Review alerts history

Monthly:
- [ ] Optimize settings
- [ ] Update documentation
- [ ] Backup data

---

## 🎯 Next Steps

1. ✅ Read `QUICK_START.md`
2. ✅ Run `python main.py`
3. ✅ Setup TradingView alert
4. ✅ Test alert locally
5. ✅ Monitor with dashboard
6. ✅ Go live!

---

## 📝 Changelog

### Version 2.0 (Current)
- ✨ Advanced webhook with auth
- ✨ Dashboard monitoring
- ✨ Enhanced logging
- ✨ Statistics & analytics

### Version 1.0
- Initial release
- Basic webhook
- MT5 integration

---

## 📄 License & Disclaimer

⚠️ **DISCLAIMER:**
- This bot is for educational purposes
- Use at your own risk
- Test on Demo account first
- Not responsible for losses
- Verify all trades manually

---

**✨ Happy Trading! 🚀**

For more help, check the source code comments or run:
```bash
python main.py --help
python test_webhook_alert.py
python dashboard.py
```
