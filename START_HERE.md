# 🤖 TradingView Alerts → MT5 Auto Trading Bot

## ⚡ Start in 2 Minutes

### 1️⃣ Run Bot
```bash
python main.py
```

### 2️⃣ Create TradingView Alert
```
Webhook URL: http://YOUR_PUBLIC_IP:5000/alert

Message (BUY):
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### 3️⃣ Test
```bash
python test_webhook_alert.py
```

## 📚 Full Documentation
- **QUICK_START.md** - 5 min setup
- **TRADINGVIEW_ALERT_SETUP.md** - Step-by-step TradingView guide
- **README_COMPLETE.md** - Complete guide

## 🔌 Key Endpoints
- `POST /alert` - Receive TradingView alerts
- `GET /status` - Bot status
- `GET /positions` - Open trades
- `GET /history` - Alert history
- `GET /stats` - Statistics

## 🎯 What You Can Do
✅ Create TradingView alerts
✅ Auto execute MT5 orders
✅ Manage SL/TP
✅ Monitor trades
✅ Track statistics

## ⚠️ Important Notes
- Test on Demo account first!
- Open Port 5000 in your Router
- Get public IP from: https://www.whatismyipaddress.com/
- Keep MT5 Terminal running

## 🚀 Commands
```bash
python main.py              # Start bot
python test_webhook_alert.py  # Test alerts
python dashboard.py         # Monitor live
```

---
**👉 Next: Read QUICK_START.md**
