# 📊 Hướng dẫn Chi Tiết: Setup TradingView Alert → MT5 Trading Bot

## 🎯 Tổng Quan
Hệ thống này cho phép bạn:
- ✅ Nhận alert từ TradingView trực tiếp
- ✅ Tự động thực hiện lệnh BUY/SELL trên MT5
- ✅ Quản lý Stop Loss và Take Profit
- ✅ Xem lịch sử giao dịch

---

## 📋 Yêu Cầu Cài Đặt

### 1️⃣ Cài Đặt Python Packages
```bash
pip install -r requirements.txt
```

**Hoặc cài lẻ:**
```bash
pip install Flask MetaTrader5 pandas requests
```

### 2️⃣ Chuẩn Bị Tài Khoản
- ✅ Tài khoản MetaTrader5 (Demo hoặc Real)
- ✅ MT5 Terminal chạy trên máy (không đóng lại)
- ✅ TradingView Account (Free hoặc Pro)

---

## 🚀 Bước 1: Chạy Bot Trên Máy Tính

### Chạy bot:
```bash
python main.py
```

**Hoặc chạy webhook riêng:**
```bash
python tradingview_webhook.py
```

**Output mong muốn:**
```
============================================================
   TradingView to MT5 Trading Bot - Main Launcher
============================================================

📋 Configuration:
   Symbol: EURUSD
   Lot Size: 0.1
   Stop Loss: 100 pips
   Take Profit: 200 pips
   Webhook Port: 5000

📍 Step 1: Initializing MT5 Handler...
📍 Step 2: Connecting to MT5...
✅ Connected to MT5
   Account: [Your Account]
   Balance: $10,000
   Equity: $10,000

📍 Step 3: Initializing TradingView Webhook...
📍 Step 4: Starting Webhook Server...

==================================================
🚀 TradingView Webhook Server
==================================================
Server running on http://0.0.0.0:5000
Public URL: http://your-public-ip:5000/alert
```

---

## 🌐 Bước 2: Setup Webhook URL Công Khai

### Xác định Public IP của bạn:

**Cách 1: Kiểm tra Online**
- Truy cập: https://www.whatismyipaddress.com/
- Ghi nhớ IP hiển thị (ví dụ: 203.0.113.45)

**Cách 2: Dùng PowerShell**
```powershell
(Invoke-WebRequest -Uri "https://api.ipify.org?format=json").Content | ConvertFrom-Json
```

**Webhook URL của bạn:**
```
http://YOUR_PUBLIC_IP:5000/alert
```
Ví dụ:
```
http://42.116.163.188:5000/alert
```
42.116.163.188
### ⚠️ Lưu Ý Quan Trọng:
- **Mở Port 5000** trên Router (Port Forwarding)
- **Firewall**: Cho phép Python.exe thông qua Windows Firewall
- **IP động**: Nếu IP thay đổi, dùng **Dynamic DNS** (e.g., DuckDNS, No-IP)

---

## 🔧 Hướng Dẫn Chi Tiết: Port Forwarding

### 📍 Bước 1: Tìm Địa Chỉ IP Cục Bộ (Local IP)

**Mở PowerShell và chạy:**
```powershell
ipconfig
```

**Tìm dòng "IPv4 Address"** (thường bắt đầu với 192.168.x.x):
```
Ethernet adapter Ethernet:
   IPv4 Address . . . . . . . . . . . : 192.168.1.100
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
```

⚠️ **Ghi nhớ:**
- **Local IP**: 192.168.1.100 (của máy bạn)
- **Gateway/Router IP**: 192.168.1.1 (địa chỉ router)

---

### 📍 Bước 2: Đăng Nhập vào Router

1. **Mở trình duyệt** (Chrome, Edge, Firefox)
2. **Nhập địa chỉ router** vào thanh địa chỉ:
   ```
   http://192.168.1.1
   ```
   hoặc
   ```
   http://192.168.0.1
   ```

3. **Đăng nhập** với:
   - **Username**: `admin` (hoặc kiểm tra mặt sau router)
   - **Password**: `admin` hoặc `123456` (hoặc kiểm tra hướng dẫn router)

⚠️ Nếu không biết password, kiểm tra:
- Mặt sau/dưới router
- Hộp đựng router
- Hoặc reset router bằng nút nhỏ

---

### 📍 Bước 3: Tìm Phần Port Forwarding

**Tùy theo nhãn hiệu router:**

#### ✅ **TP-Link**
1. Chọn: **Advanced → Port Forwarding** (hoặc NAT)
2. Hoặc: **NAT → Port Forwarding**

#### ✅ **D-Link**
1. Chọn: **Advanced → Port Forwarding**
2. Hoặc: **NAT → Virtual Server**

#### ✅ **Linksys/Netgear**
1. Chọn: **Advanced → Port Forwarding**
2. Hoặc: **Port Management**

#### ✅ **Asus**
1. Chọn: **Advanced Settings → Port Forwarding**
2. Hoặc: **NAT → Port Mapping**

---

### 📍 Bước 4: Tạo Port Forwarding Rule

**Điền các thông tin sau:**

| Tham Số | Giá Trị |
|---------|--------|
| **Service Name** | `Trading_Bot` (hoặc tên bất kỳ) |
| **External Port** | `5000` |
| **Internal Port** | `5000` |
| **Internal IP** | `192.168.1.100` (Local IP của bạn) |
| **Protocol** | `TCP` (hoặc TCP+UDP) |
| **Enable** | ✅ Bật |

**Ví dụ TP-Link:**
```
Service Name: Trading_Bot
External Port: 5000
Internal Port: 5000
Internal IP Address: 192.168.1.100
Protocol: TCP
Status: Enable
```

**Nhấn:** `Save` hoặc `Apply`

---

### 📍 Bước 5: Kiểm Tra Port Forwarding

#### 🔍 **Cách 1: Kiểm Tra Online**

1. Truy cập: https://www.yougetsignal.com/tools/open-ports/
2. Nhập Port: `5000`
3. Nhấn: **Check**
   - ✅ **Open** = Port mở thành công
   - ❌ **Closed** = Port chưa mở

#### 🔍 **Cách 2: Kiểm Tra bằng PowerShell**

```powershell
Test-NetConnection -ComputerName YOUR_PUBLIC_IP -Port 5000 -Verbose
```

**Thay `YOUR_PUBLIC_IP` bằng IP công khai của bạn:**
```powershell
Test-NetConnection -ComputerName 42.116.163.188 -Port 5000 -Verbose
```

**Kết quả thành công:**
```
TcpTestSucceeded : True
```

---

### 📍 Bước 6: Windows Firewall

**Đảm bảo Python có thể sử dụng Port 5000:**

1. **Mở Windows Defender Firewall** (Tìm trong Start)
2. **Nhấn:** "Allow an app through firewall"
3. **Tìm:** `python.exe` hoặc `Python`
4. **Tích vào:**
   - ✅ Private
   - ✅ Public
5. **Nhấn:** `OK`

**Hoặc dùng PowerShell (Quản trị viên):**
```powershell
New-NetFirewallRule -DisplayName "Trading Bot Port 5000" -Direction Inbound -LocalPort 5000 -Protocol TCP -Action Allow
```

---

### 📍 Bước 7: Khởi Động Bot và Test

**Chạy bot:**
```bash
python main.py
```

**Test Webhook từ PowerShell:**
```powershell
$url = "http://YOUR_PUBLIC_IP:5000/alert"
$body = @{
    action = "BUY"
    symbol = "XAUUSD"
    lot_size = 0.1
} | ConvertTo-Json

Invoke-WebRequest -Uri $url -Method POST -ContentType "application/json" -Body $body
```

**Kết quả thành công:**
```json
{
  "status": "success",
  "message": "Buy order executed",
  "timestamp": "2024-01-13 15:30:45"
}
```

---

### 🚨 Troubleshooting Port Forwarding

| Vấn Đề | Giải Pháp |
|--------|----------|
| **Port vẫn Closed** | • Kiểm tra lại Local IP trong router<br>• Kiểm tra Protocol (TCP/UDP)<br>• Reboot router |
| **Bot chạy nhưng URL không hoạt động** | • Kiểm tra Public IP có đúng không<br>• Kiểm tra Windows Firewall<br>• Kiểm tra Python.exe được allow |
| **Port Forwarding không tìm thấy** | • Đăng nhập lại router<br>• Kiểm tra loại router<br>• Cập nhật firmware router |
| **IP công khai thay đổi** | • Dùng **Dynamic DNS** (DuckDNS, No-IP)<br>• Hoặc cấu hình IP tĩnh từ router |

---

### 🔐 An Toàn Port Forwarding

⚠️ **Lưu Ý Bảo Mật:**
- Port mở = máy của bạn có thể bị truy cập từ internet
- **Chỉ mở port cần thiết**
- **Dùng Firewall để chặn IP không xác định**
- **Thay đổi port mặc định nếu có thể** (ví dụ: 8080 thay vì 5000)
- **Dùng API Key hoặc authentication** để bảo vệ endpoint

---

---

## 📱 Bước 3: Cấu Hình TradingView Alert

### Tạo Alert trong TradingView:

1. **Mở biểu đồ** trên TradingView
2. **Nhấn vào "Alert"** (chuông trong toolbar)
3. **Chọn "Create Alert"**

### Cấu Hình Alert:

**Tab "Condition":**
- Chọn indicator (ví dụ: Moving Average, Crossover, v.v.)
- Thiết lập điều kiện kích hoạt

**Tab "Notifications":**
- ✅ Chọn: **"Webhook URL"**
- Nhập URL: `http://YOUR_PUBLIC_IP:5000/alert`
- ✅ Chọn: **"Once per bar close"** (để tránh alerts trùng lặp)

**Tab "Message":**

Sao chép một trong các message format dưới đây:

#### 📈 Lệnh BUY:
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

#### 📉 Lệnh SELL:
```json
{
  "action": "SELL",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

#### 🔐 Đóng Vị Trí:
```json
{
  "action": "CLOSE"
}
```

#### 🔧 Tuỳ Chỉnh Tham Số:
```json
{
  "action": "BUY",
  "symbol": "EURUSD",
  "lot_size": 0.5,
  "stop_loss": 150,
  "take_profit": 300
}
```

---

## ✅ Bước 4: Test Webhook

### Test trực tiếp trên máy tính:

**Mở PowerShell và chạy:**
```powershell
$url = "http://localhost:5000/alert"
$body = @{
    action = "BUY"
    symbol = "XAUUSD"
    lot_size = 0.1
    stop_loss = 100
    take_profit = 200
} | ConvertTo-Json

Invoke-WebRequest -Uri $url -Method POST -ContentType "application/json" -Body $body
```

**Response thành công:**
```json
{
  "status": "success",
  "message": "Buy order executed",
  "timestamp": "2024-01-13 15:30:45"
}
```

### Test từ TradingView:
1. Tạo một alert test
2. Tích vào "Trigger alert now" (hoặc test thủ công)
3. Kiểm tra MT5 xem lệnh có được thực hiện không

---

## 📊 API Endpoints

### 1. **POST /alert** - Nhận Alert
```bash
curl -X POST http://localhost:5000/alert \
  -H "Content-Type: application/json" \
  -d '{"action": "BUY", "symbol": "EURUSD", "lot_size": 0.1}'
```

### 2. **GET /status** - Kiểm Tra Trạng Thái
```bash
curl http://localhost:5000/status
```

**Response:**
```json
{
  "status": "running",
  "connected": true,
  "symbol": "EURUSD",
  "lot_size": 0.1,
  "open_positions": 2,
  "account": {
    "balance": 10000,
    "equity": 10050,
    "profit": 50
  }
}
```

### 3. **GET /positions** - Xem Vị Trí Mở
```bash
curl http://localhost:5000/positions
```

### 4. **GET /history** - Lịch Sử Alert
```bash
curl http://localhost:5000/history?limit=10
```

### 5. **GET /health** - Health Check
```bash
curl http://localhost:5000/health
```

---

## ⚙️ Cấu Hình Nâng Cao

### Thay Đổi Symbol Mặc Định:

Sửa trong `main.py`:
```python
CONFIG = {
    "symbol": "XAUUSD",      # Thay đổi symbol
    "lot_size": 0.5,         # Thay đổi lot size
    "stop_loss": 150,        # Thay đổi SL
    "take_profit": 300,      # Thay đổi TP
    "webhook_port": 5000
}
```

### Thay Đổi Port:
```python
CONFIG = {
    "webhook_port": 8080     # Dùng port khác
}
```

---

## 🐛 Troubleshooting

### ❌ "Cannot connect to MT5"
- Kiểm tra MT5 Terminal có chạy không
- Kiểm tra account login vào MT5
- Xem lại login/password trong `mt5_handler.py`

### ❌ "Webhook URL không hoạt động"
- Kiểm tra Public IP chính xác
- Mở Port 5000 trong Router (Port Forwarding)
- Kiểm tra Windows Firewall

### ❌ "Alert được nhận nhưng lệnh không thực hiện"
- Kiểm tra format JSON trong alert
- Kiểm tra symbol tồn tại trong MT5
- Kiểm tra margin có đủ không

### ✅ Debug: Xem Console Output
- Mở bot, nhận alert, xem thông báo chi tiết trong console

---

## 📈 Ví Dụ Thực Tế: Trading XAUUSD

### Alert từ MA Crossover:
```json
{
  "action": "BUY",
  "symbol": "XAUUSD",
  "lot_size": 0.1,
  "stop_loss": 100,
  "take_profit": 200
}
```

### Kết Quả:
1. Alert từ TradingView gửi tới webhook
2. Bot nhận alert
3. Bot mở lệnh BUY XAUUSD 0.1 lot
4. Stop Loss đặt ở -100 pips
5. Take Profit đặt ở +200 pips
6. Lịch sử được lưu trong `/history`

---

## 🔐 An Toàn & Bảo Mật

### Khuyến Nghị:
1. **Chỉ test trên Demo account trước**
2. **Kiểm tra kỹ alert trước khi chạy Real**
3. **Đặt limit lot size phù hợp**
4. **Giám sát 24/7 hoặc dùng VPS**

### Bảo Vệ Public IP:
- Dùng **Firewall rules** chặn IP không xác định
- Dùng **API Key** (tuỳ chỉnh thêm code)
- Dùng **Dynamic DNS** cho IP động

---

## 📞 Cần Giúp Đỡ?

### Files Cần Kiểm Tra:
- `main.py` - Entry point
- `mt5_handler.py` - Kết nối MT5
- `tradingview_webhook.py` - Webhook handler
- `requirements.txt` - Dependencies

### Lệnh Tính Năng:
```bash
# Test MT5 connection
python test_mt5_connection.py

# Test Webhook Server
python test_webhook_server.py

# Chạy Bot chính
python main.py
```

---

**✨ Chúc bạn thành công với trading bot! 🚀**
