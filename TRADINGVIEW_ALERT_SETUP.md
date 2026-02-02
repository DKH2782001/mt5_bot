# 📱 Hướng Dẫn Chi Tiết: Cấu Hình TradingView Alert

## 📌 Tóm Tắt
Bạn sẽ setup một TradingView Alert để gửi lệnh trading tự động tới MT5 qua webhook.

---

## 🎯 Yêu Cầu Chuẩn Bị

✅ Bot đang chạy (`python main.py`)
✅ Public IP của bạn (từ https://www.whatismyipaddress.com/)
✅ Port 5000 đã mở (Port Forwarding trong Router)
✅ TradingView Account (Free hoặc Pro)

---

## 📊 Bước 1: Mở TradingView Biểu Đồ

1. **Truy cập TradingView:** https://www.tradingview.com/
2. **Nhập symbol:** XAUUSD (hoặc symbol bạn muốn)
3. **Chọn timeframe:** 4H hoặc 1H (phù hợp với chiến lược)
4. **Ghi nhớ:** Có thể dùng Strategy hoặc Indicator

### Ví Dụ Chiến Lược:
- **Signal BUY:** Moving Average 20 crossover trên Close
- **Signal SELL:** Moving Average 20 crossover dưới Close

---

## 🔔 Bước 2: Tạo Alert

### Cách 1: Từ Indicator

1. **Thêm Indicator** (ví dụ: Moving Average)
   - Click "Indicators" → Search "Moving Average"
   - Chọn "MA" → Click thêm

2. **Thiết Lập MA:**
   - Period: 20
   - Source: Close
   - Style: Line

### Cách 2: Từ Strategy

1. **Tìm Strategy:**
   - Có thể dùng Strategy có sẵn
   - Hoặc tạo Strategy riêng

---

## ⚙️ Bước 3: Create Alert (Tạo Alert)

### Cách Tạo:

**Phương pháp 1: Từ Indicator**
1. Nhấp vào biểu tượng **Chuông (Alert)** ở thanh công cụ
2. Chọn **"Create Alert"**

**Phương pháp 2: Từ Strategy**
1. Click vào Strategy name
2. Chọn **"Create Alert from..."**

### Cửa Sổ Alert Sẽ Mở:

```
┌─────────────────────────────────────────┐
│ Create Alert - XAUUSD H4                │
├─────────────────────────────────────────┤
│                                         │
│ ✓ Alert Condition                       │
│   [Settings] [Message] [Notifications]  │
│                                         │
│ Select condition:                       │
│   ◉ Indicator crosses above/below       │
│   ○ Indicator crosses above             │
│   ○ Indicator crosses below             │
│   ○ Custom condition                    │
│                                         │
│ [Create] [Cancel]                       │
└─────────────────────────────────────────┘
```

---

## 🎯 Bước 4: Thiết Lập Condition (Điều Kiện)

### Tab "Settings":

1. **Select Indicator:**
   - Chọn Moving Average mà bạn vừa thêm

2. **Select Condition:**
   ```
   ◉ MA crosses above Close (BUY Signal)
   ○ MA crosses below Close (SELL Signal)
   ```

3. **Frequency:**
   ```
   ✓ Once Per Bar Close
   ```
   ⚠️ **QUAN TRỌNG:** Chọn "Once Per Bar Close" để tránh alert trùng lặp

4. **Expiration:**
   ```
   ○ Never (Recommended)
   ○ After 1 hour / 1 day / etc
   ```

---

## 📨 Bước 5: Tab Message (Nội Dung Alert)

### Copy & Paste Message:

**Ví Dụ: BUY Signal**

```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

**Ví Dụ: SELL Signal**

```json
{
  "action": "SELL",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### Message Format Rules:
- ✅ Phải là JSON format
- ✅ Phải có field "action"
- ✅ Phải có dấu ngoặc kép "{}"
- ❌ Không có dấu phẩy thừa

---

## 🌐 Bước 6: Tab Notifications (Webhook URL)

### Cấu Hình:

1. **Chọn "Webhook URL"**
   ```
   ☑ Webhook URL
   ```

2. **Nhập URL của bạn:**
   ```
   http://YOUR_PUBLIC_IP:5000/alert
   ```

   **Ví dụ:**
   ```
   http://203.0.113.45:5000/alert
   ```

3. **Các tùy chọn khác (tuỳ ý):**
   ```
   ☑ Notify in app
   ☑ Show toast notification
   ☑ Send email
   ☑ Play sound
   ```

### 🔐 Nếu Dùng Authentication:

Thêm header custom:
```
Authorization: Bearer YOUR_API_KEY
```

(Nếu bạn setup API key trong bot)

---

## ✅ Bước 7: Kiểm Tra & Lưu

1. **Review tất cả settings:**
   - ✓ Condition đúng
   - ✓ Message format đúng
   - ✓ Webhook URL chính xác
   - ✓ Once per bar close được chọn

2. **Click "Create"**

3. **Alert được tạo thành công!**

---

## 🧪 Bước 8: Test Alert

### Test Local (trên máy):

```bash
# Terminal, chạy test script
python test_webhook_alert.py
```

Chọn option 3 để test BUY alert.

### Test từ TradingView:

**Cách 1: Tự Động Trigger**
1. Mở Alert (chuông)
2. Tìm Alert vừa tạo
3. Click nút "Trigger alert now"
4. Kiểm tra MT5 - có order mới không?
5. Kiểm tra console bot - nhận alert không?

**Cách 2: Chờ Signal Thực Tế**
1. Chờ MA crossover xảy ra
2. Alert sẽ tự động gửi
3. Lệnh sẽ thực hiện trên MT5

---

## 📊 Monitoring

### Kiểm Tra Trạng Thái Bot:

**Terminal:**
```bash
curl http://localhost:5000/status
```

**Response:**
```json
{
  "status": "running",
  "connected": true,
  "symbol": "XAUUSD",
  "open_positions": 1,
  "account": {
    "balance": 10000,
    "equity": 10050
  }
}
```

### Xem Lịch Sử Alert:

```bash
curl http://localhost:5000/history?limit=10
```

---

## ⚠️ Troubleshooting

### ❌ Alert tạo nhưng không gửi tới bot

**Kiểm tra:**
1. Webhook URL chính xác? (với public IP)
2. Port 5000 mở trong Router?
3. Bot đang chạy?
4. Firewall cho phép?

**Test:**
```bash
# Từ máy tính khác
curl -X POST http://YOUR_PUBLIC_IP:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action":"BUY"}'
```

### ❌ Alert gửi được nhưng order không thực hiện

**Kiểm tra:**
1. Format JSON đúng?
2. MT5 terminal đang chạy?
3. Account đã login?
4. Symbol tồn tại trên MT5?
5. Margin có đủ?

**Check console bot:**
- Xem thông báo lỗi chi tiết

### ❌ Receive alert nhiều lần

**Giải pháp:**
- Đảm bảo **"Once Per Bar Close"** được chọn
- Nếu vẫn nhiều, thêm delay trong bot

---

## 💡 Advanced Tips

### 1. Multiple Alerts (Nhiều Alert)

Bạn có thể tạo nhiều alert cho cùng 1 biểu đồ:
- 1 Alert cho BUY (MA cross above)
- 1 Alert cho SELL (MA cross below)

### 2. Khác Symbol/Lot Size

Sửa JSON message cho từng alert:
```json
{
  "action": "BUY",
  "symbol": "EURUSD",      // Symbol khác
  "lot_size": 0.5,         // Lot size khác
  "stop_loss": 150,
  "take_profit": 300
}
```

### 3. Thay Đổi Parameters Động

Có thể sửa SL/TP trong message:
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 200,        // Tăng SL
  "take_profit": 400       // Tăng TP
}
```

---

## 📋 Checklist Hoàn Chỉnh

- [ ] Bot đang chạy
- [ ] Public IP xác định
- [ ] Port 5000 mở
- [ ] TradingView Account ready
- [ ] Symbol chọn (XAUUSD)
- [ ] Timeframe chọn (4H)
- [ ] Indicator setup (MA 20)
- [ ] Alert condition setup
- [ ] Alert message JSON format đúng
- [ ] Webhook URL chính xác
- [ ] "Once per bar close" chọn
- [ ] Test alert locally
- [ ] Test trigger alert
- [ ] Kiểm tra MT5 có order không

---

## 🎬 Video Tutorial

Có thể tìm trên YouTube:
- "TradingView Webhook Alert Setup"
- "Integrate TradingView with MetaTrader5"

---

## 📞 Support Files

- `main.py` - Chạy bot
- `test_webhook_alert.py` - Test webhook
- `QUICK_START.md` - Quick guide
- `tradingview_webhook.py` - Webhook handler

---

## 🚀 Next Steps Sau Khi Setup

1. ✅ Test alert local
2. ✅ Test trigger manual
3. ✅ Chờ signal thực tế
4. ✅ Monitor lệnh trên MT5
5. ✅ Kiểm tra lợi nhuận
6. ✅ Optimize chiến lược (nếu cần)
7. ✅ Go Live! 🎉

---

**Chúc bạn thành công! Nếu có vấn đề, check console bot hoặc test_webhook_alert.py.** 🚀

