# Connection Timeout Troubleshooting Guide

## ❌ Error: HTTPConnectionPool Read Timeout

### What This Means
The error `HTTPConnectionPool(host='118.27.192.16', port=80): Read timed out. (read timeout=5)` means:
- Your application tried to connect to `118.27.192.16:80`
- The server didn't respond within 5 seconds
- The connection was terminated

## ✅ Solutions Applied

### 1. **Increased All Timeout Values**
All HTTP request timeouts have been increased from 5 seconds to 15 seconds in:
- `dashboard.py` - Dashboard monitoring
- `check_bot.py` - Bot status checking
- `diagnose_connection.py` - Connection diagnostics
- `test_webhook_alert.py` - Webhook testing
- `test_webhook_client.py` - Client testing
- `test_buy_alert.py` - Trade alert testing

### 2. **Improved Error Handling**
Added specific error handlers for:
- `requests.exceptions.Timeout` - For timeout errors
- `requests.exceptions.ConnectionError` - For connection failures
- Better error messages showing what went wrong

### 3. **Created Configuration File**
New file `connection_config.py` allows you to:
- Centrally manage all timeout settings
- Easily adjust timeouts without editing multiple files
- Configure retry behavior

## 🔧 Additional Troubleshooting Steps

### If You Still Get Timeout Errors:

#### 1. **Increase Timeout Further**
Edit `connection_config.py`:
```python
CONNECTION_TIMEOUT = 30  # Increase to 30 seconds
READ_TIMEOUT = 30
REQUEST_TIMEOUT = 30
```

#### 2. **Test Local Connection First**
Before testing with public IP, verify bot works locally:
```bash
python check_bot.py
```

#### 3. **Check If Bot Is Actually Running**
```bash
# Start the bot
python main.py

# In another terminal, test it
python check_bot.py
```

#### 4. **Verify Port 80 Is Accessible**
Port 80 may be blocked. Try a different port:

Edit `main.py`:
```python
CONFIG = {
    "webhook_port": 8080,  # Changed from 80 to 8080
    ...
}
```

#### 5. **Check Windows Firewall**
```powershell
# Run as Administrator
New-NetFirewallRule -DisplayName "MT5 Bot" -Direction Inbound -Protocol TCP -LocalPort 80 -Action Allow
```

#### 6. **Test Public IP Connectivity**
```bash
python diagnose_connection.py
```

This will test:
- Local connection (localhost)
- Network connection (local IP)
- Public connection (public IP)

#### 7. **Use Port Forwarding**
If using router, ensure port 80 is forwarded to your computer:
1. Access router admin panel (usually 192.168.1.1)
2. Find "Port Forwarding" or "Virtual Server"
3. Forward external port 80 to your local IP port 80

#### 8. **Check ISP Restrictions**
Some ISPs block port 80. Solutions:
- Use a different port (8080, 8000, 5000)
- Use a VPN service
- Use cloud hosting (DigitalOcean, AWS, etc.)

## 📊 Testing Sequence

Test in this order to isolate the issue:

```bash
# 1. Test localhost (should always work if bot is running)
curl http://localhost:80

# 2. Test local network IP
curl http://192.168.x.x:80

# 3. Test public IP (requires port forwarding)
curl http://118.27.192.16:80

# 4. Use check_bot script
python check_bot.py

# 5. Use dashboard
python dashboard.py
```

## 🌐 Network Diagram

```
TradingView Alert
       ↓
[Internet] → [Your Router] → [Port Forward: 80] → [Your PC: 80] → MT5 Bot
                                                         ↓
                                                     MT5 Terminal
```

## ⚡ Quick Fixes

### Fix 1: Use Localhost for Testing
```python
# In dashboard.py or test scripts, change:
webhook_url = "http://localhost:80"  # Instead of public IP
```

### Fix 2: Change to Non-Privileged Port
```python
# Port 80 requires admin rights on Windows
# Use port 8080 instead:
CONFIG = {
    "webhook_port": 8080,
    ...
}
```

### Fix 3: Run as Administrator
```bash
# Right-click PowerShell, select "Run as Administrator"
python main.py
```

## 📝 Verification Checklist

- [ ] MT5 Terminal is running
- [ ] MT5 account is logged in
- [ ] Bot script (main.py) is running
- [ ] Port 80 (or chosen port) is open in firewall
- [ ] Port forwarding is configured in router
- [ ] Public IP is correct (check https://whatismyip.com)
- [ ] No other application is using port 80
- [ ] Windows Defender allows Python connections

## 🆘 Still Having Issues?

### Check These Log Files:
```bash
# Check if bot is actually receiving requests
# Look at the console where main.py is running
```

### Get Detailed Diagnostics:
```bash
python diagnose_connection.py
```

### Test Specific Endpoints:
```bash
# Test if server responds at all
python -c "import requests; print(requests.get('http://localhost:80', timeout=10).status_code)"
```

## 💡 Best Practices

1. **Start Local, Then Go Public**
   - Test with localhost first
   - Then test with local network IP
   - Finally test with public IP

2. **Use Appropriate Timeouts**
   - Localhost: 5-10 seconds
   - Local network: 10-15 seconds
   - Public internet: 15-30 seconds

3. **Monitor Logs**
   - Always check console output
   - Look for error messages
   - Verify each connection attempt

4. **Security**
   - Don't expose bot directly to internet without security
   - Use HTTPS in production
   - Implement authentication for webhooks

## 📚 Related Files

- `connection_config.py` - Timeout configuration
- `check_bot.py` - Bot status checker
- `diagnose_connection.py` - Connection diagnostics
- `dashboard.py` - Real-time monitoring
- `main.py` - Main bot launcher

---

**Last Updated:** February 6, 2026  
**Changes Made:** Increased all timeouts from 5s to 15s, improved error handling
