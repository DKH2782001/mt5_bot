"""
Hướng dẫn HTTP Methods: GET vs POST
Giải thích vấn đề "Method Not Allowed"
"""

def print_guide():
    print("\n" + "="*70)
    print("  🌐 HTTP METHODS: GET vs POST")
    print("="*70 + "\n")
    
    # 1. Explanation
    print("1️⃣  WHAT IS HTTP METHOD?")
    print("-" * 70)
    print("""
    HTTP Method = Cách bạn gửi yêu cầu đến server
    
    🔹 GET:  Yêu cầu lấy dữ liệu (không gửi dữ liệu lớn)
    🔹 POST: Gửi dữ liệu đến server (có thể gửi JSON lớn)
    """)
    
    # 2. Difference
    print("2️⃣  GET vs POST")
    print("-" * 70)
    print("""
    ┌─────────────┬────────────────────┬─────────────────────┐
    │ Tiêu chí    │ GET                │ POST                │
    ├─────────────┼────────────────────┼─────────────────────┤
    │ Dùng để     │ Lấy dữ liệu        │ Gửi dữ liệu        │
    │ Gửi JSON    │ ❌ KHÔNG           │ ✅ CÓ               │
    │ Gửi Form    │ URL params (nhỏ)   │ Body (lớn)          │
    │ Từ Browser  │ ✅ Auto (link)     │ ❌ Cần form/code    │
    │ An toàn     │ ✅ Có (readonly)   │ ❌ Cẩn thận         │
    │ Cache       │ ✅ Có              │ ❌ Không            │
    └─────────────┴────────────────────┴─────────────────────┘
    """)
    
    # 3. Real Examples
    print("3️⃣  REAL EXAMPLES")
    print("-" * 70)
    print("""
    ✅ GET: Browser, Search Bar
    https://www.google.com/search?q=bitcoin
                                   └─ URL Parameter
    
    ✅ POST: Form Submission, JSON Data
    Send to server:
    {
      "action": "BUY",
      "symbol": "XAUUSD"
    }
    """)
    
    # 4. Your Problem
    print("4️⃣  YOUR PROBLEM: 'Method Not Allowed'")
    print("-" * 70)
    print("""
   ❌ You did:   Browser access → http://192.168.100.108:80/alert
                  Browser uses GET request automatically
    
    ❌ Server expected: POST request with JSON data
    
    💡 Server response: "405 Method Not Allowed"
                        "You used GET, but I only accept POST"
    """)
    
    # 5. Solutions
    print("5️⃣  SOLUTIONS")
    print("-" * 70)
    print("""
    ✅ OPTION 1: Use Python Script (Recommended)
    $ python test_webhook_alert.py
    
    ✅ OPTION 2: Use PowerShell (Windows)
   $url = "http://192.168.100.108:80/alert"
    $body = @{
        action = "BUY"
        symbol = "XAUUSD"
        lot_size = 0.1
    } | ConvertTo-Json
    
    Invoke-WebRequest -Uri $url -Method POST `
      -ContentType "application/json" -Body $body
    
    ✅ OPTION 3: Use curl (Linux/Mac/Windows)
   curl -X POST http://192.168.100.108:80/alert \\
      -H "Content-Type: application/json" \\
      -d '{"action":"BUY","symbol":"XAUUSD","lot_size":0.1}'
    
    ✅ OPTION 4: Use Postman (GUI Tool)
    1. Download: https://www.postman.com/
    2. Create new POST request
   3. URL: http://192.168.100.108:80/alert
    4. Body → Raw → JSON
    5. Paste: {"action":"BUY","symbol":"XAUUSD"}
    6. Click Send
    """)
    
    # 6. Check Status
    print("6️⃣  HOW TO CHECK STATUS (GET is OK)")
    print("-" * 70)
    print("""
    These GET requests are allowed:
    
   ✅ http://192.168.100.108:80/status
       → Shows bot status
    
   ✅ http://192.168.100.108:80/health
       → Health check
    
   ✅ http://192.168.100.108:80/positions
       → Show open positions
    
   ✅ http://192.168.100.108:80/history
       → Show alert history
    
    But /alert endpoint ONLY accepts POST!
    """)
    
    # 7. Quick Test
    print("7️⃣  QUICK TEST NOW")
    print("-" * 70)
    print("""
    Test 1: Check if bot is running (GET - OK)
   $ curl http://192.168.100.108:80/status
    
    Result should be:
    {"status":"running","connected":true,...}
    
    Test 2: Send BUY alert (POST - OK)
   $ curl -X POST http://192.168.100.108:80/alert \\
            -H "Content-Type: application/json" \\
            -d '{"action":"BUY","symbol":"XAUUSD"}'
    
    Result should be:
    {"status":"success","message":"Buy order executed",...}
    """)
    
    # 8. Summary
    print("8️⃣  SUMMARY")
    print("-" * 70)
    print("""
    ❌ DON'T:
    - Visit /alert in browser (uses GET)
    - Assume all endpoints accept GET
    
    ✅ DO:
    - Use Python test script
    - Use POST for /alert
    - Use GET for /status, /health, /positions, /history
    """)
    
    print("="*70 + "\n")

if __name__ == "__main__":
    print_guide()
