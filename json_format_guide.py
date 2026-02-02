"""
Hướng dẫn JSON format cho TradingView Webhook Alert
Giúp bạn hiểu đúng cách gửi alert
"""

JSON_EXAMPLES = {
    "BUY_ORDER": {
        "description": "Mở lệnh MUA",
        "format": {
            "action": "BUY",
            "symbol": "XAUUSD",
            "lot_size": 0.1,
            "stop_loss": 100,
            "take_profit": 200
        },
        "example": """{
    "action": "BUY",
    "symbol": "XAUUSD",
    "lot_size": 0.1,
    "stop_loss": 100,
    "take_profit": 200
}"""
    },
    
    "SELL_ORDER": {
        "description": "Mở lệnh BÁN",
        "format": {
            "action": "SELL",
            "symbol": "EURUSD",
            "lot_size": 0.5,
            "stop_loss": 150,
            "take_profit": 300
        },
        "example": """{
    "action": "SELL",
    "symbol": "EURUSD",
    "lot_size": 0.5,
    "stop_loss": 150,
    "take_profit": 300
}"""
    },
    
    "CLOSE_POSITION": {
        "description": "Đóng tất cả vị trí",
        "format": {
            "action": "CLOSE"
        },
        "example": """{
    "action": "CLOSE"
}"""
    },
    
    "MINIMAL_BUY": {
        "description": "BUY với cấu hình tối thiểu",
        "format": {
            "action": "BUY",
            "symbol": "XAUUSD"
        },
        "example": """{
    "action": "BUY",
    "symbol": "XAUUSD"
}"""
    }
}

def print_json_guide():
    """In hướng dẫn JSON"""
    print("\n" + "="*70)
    print("  📋 JSON FORMAT GUIDE FOR TRADINGVIEW ALERTS")
    print("="*70 + "\n")
    
    # 1. Field Requirements
    print("1️⃣  REQUIRED FIELDS")
    print("-" * 70)
    print("""
    ✅ action (REQUIRED)
       - Values: "BUY", "SELL", "CLOSE"
       - Example: "action": "BUY"
    
    ✅ symbol (REQUIRED for BUY/SELL, not needed for CLOSE)
       - Values: Any MT5 symbol (XAUUSD, EURUSD, GBPUSD, etc.)
       - Example: "symbol": "XAUUSD"
    
    ✅ lot_size (OPTIONAL - uses default if not provided)
       - Values: Any positive number (0.1, 0.5, 1.0, etc.)
       - Example: "lot_size": 0.1
       - Default: 0.1 (from main.py config)
    
    ✅ stop_loss (OPTIONAL - uses default if not provided)
       - Values: Pips (100, 150, 200, etc.)
       - Example: "stop_loss": 100
       - Default: 100 (from main.py config)
    
    ✅ take_profit (OPTIONAL - uses default if not provided)
       - Values: Pips (200, 300, 500, etc.)
       - Example: "take_profit": 200
       - Default: 200 (from main.py config)
    """)
    
    # 2. JSON Syntax Rules
    print("2️⃣  JSON SYNTAX RULES")
    print("-" * 70)
    print("""
    ⚠️  MUST FOLLOW:
    
    ✓ Use double quotes for strings: "action" NOT 'action'
    ✓ Use colon for key-value: "action": "BUY"
    ✓ Separate fields with comma: "action": "BUY", "symbol": "XAUUSD"
    ✓ No trailing comma after last field
    ✓ Use proper braces: { ... }
    ✓ Numbers WITHOUT quotes: "lot_size": 0.1 NOT "lot_size": "0.1"
    
    ❌ DON'T DO:
    
    ✗ Single quotes: 'action' (wrong)
    ✗ No quotes: action (wrong)
    ✗ Equals sign: "action" = "BUY" (wrong)
    ✗ Trailing comma: "take_profit": 200, (wrong)
    ✗ Missing braces: "action": "BUY" (wrong)
    """)
    
    # 3. Examples
    print("3️⃣  JSON EXAMPLES")
    print("-" * 70)
    
    for key, item in JSON_EXAMPLES.items():
        print(f"\n📌 {item['description'].upper()}")
        print(f"   {item['example']}")
    
    # 4. Common Errors
    print("\n4️⃣  COMMON ERRORS & FIXES")
    print("-" * 70)
    print("""
    ❌ ERROR 1: Using single quotes
       WRONG:  {'action': 'BUY', 'symbol': 'XAUUSD'}
       RIGHT:  {"action": "BUY", "symbol": "XAUUSD"}
    
    ❌ ERROR 2: Numbers as strings
       WRONG:  {"lot_size": "0.1", "stop_loss": "100"}
       RIGHT:  {"lot_size": 0.1, "stop_loss": 100}
    
    ❌ ERROR 3: Missing or extra quotes
       WRONG:  {action: "BUY"}
       RIGHT:  {"action": "BUY"}
    
    ❌ ERROR 4: Trailing comma
       WRONG:  {"action": "BUY", "symbol": "XAUUSD",}
       RIGHT:  {"action": "BUY", "symbol": "XAUUSD"}
    
    ❌ ERROR 5: Wrong quote types
       WRONG:  {"action": 'BUY'}
       RIGHT:  {"action": "BUY"}
    """)
    
    # 5. Validation
    print("5️⃣  HOW TO VALIDATE JSON")
    print("-" * 70)
    print("""
    Use online JSON validator:
    https://jsonlint.com/
    
    Steps:
    1. Paste your JSON into the validator
    2. Click "Validate JSON"
    3. If ✅ Valid - you can use it
    4. If ❌ Invalid - fix the error shown
    """)
    
    # 6. Testing
    print("6️⃣  HOW TO TEST ALERTS")
    print("-" * 70)
    print("""
    Method 1: Interactive Test
    $ python test_webhook_alert.py
    
    Method 2: Automatic Test
    $ python test_webhook_alert.py "http://localhost:80/alert"
    
    Method 3: PowerShell Test
    $url = "http://localhost:80/alert"
    $body = @{
        action = "BUY"
        symbol = "XAUUSD"
        lot_size = 0.1
    } | ConvertTo-Json
    
    Invoke-WebRequest -Uri $url -Method POST `
      -ContentType "application/json" -Body $body
    """)
    
    # 7. TradingView Alert Configuration
    print("7️⃣  TRADINGVIEW ALERT MESSAGE FORMAT")
    print("-" * 70)
    print("""
    In TradingView Alert Message field, paste:
    
    For BUY:
    {"action":"BUY","symbol":"XAUUSD","lot_size":0.1,"stop_loss":100,"take_profit":200}
    
    For SELL:
    {"action":"SELL","symbol":"EURUSD","lot_size":0.5,"stop_loss":150,"take_profit":300}
    
    For CLOSE:
    {"action":"CLOSE"}
    """)
    
    print("="*70 + "\n")

def test_json_validity():
    """Test JSON validity"""
    import json
    
    print("\n" + "="*70)
    print("  🧪 TEST JSON VALIDITY")
    print("="*70 + "\n")
    
    test_cases = [
        ("✅ CORRECT BUY", '{"action":"BUY","symbol":"XAUUSD","lot_size":0.1}', True),
        ("❌ WRONG - Single quotes", "{'action':'BUY'}", False),
        ("❌ WRONG - Trailing comma", '{"action":"BUY",}', False),
        ("❌ WRONG - Missing quotes on key", '{action:"BUY"}', False),
        ("✅ CORRECT SELL", '{"action":"SELL","symbol":"EURUSD","lot_size":0.5}', True),
        ("✅ CORRECT CLOSE", '{"action":"CLOSE"}', True),
    ]
    
    for name, json_str, should_pass in test_cases:
        try:
            json.loads(json_str)
            is_valid = True
        except:
            is_valid = False
        
        status = "✅" if is_valid == should_pass else "❌"
        result = "VALID" if is_valid else "INVALID"
        print(f"{status} {name:30} → {result}")
        print(f"   JSON: {json_str}\n")

if __name__ == "__main__":
    print_json_guide()
    test_json_validity()
