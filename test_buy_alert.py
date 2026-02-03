#!/usr/bin/env python3
"""
Test BUY alert đơn giản
Chạy: python test_buy_alert.py
"""
import requests
import json

def test_buy_alert():
    url = 'http://localhost:80/alert'
    payload = {
        'action': 'BUY',
        'symbol': 'XAUUSD',
        'lot_size': 0.1,
        'stop_loss': 10000,
        'take_profit': 20000
    }

    print('\n' + '='*60)
    print('  TEST BUY ALERT')
    print('='*60 + '\n')
    
    print('Sending BUY alert to:', url)
    print('\nPayload:')
    print(json.dumps(payload, indent=2))
    print()

    try:
        response = requests.post(url, json=payload, timeout=5)
        print(f'Status Code: {response.status_code}')
        print('\nResponse:')
        print(json.dumps(response.json(), indent=2))
        
        if response.status_code == 200:
            print('\n✅ BUY Alert sent successfully!')
        else:
            print('\n❌ BUY Alert failed!')
            
    except Exception as e:
        print(f'❌ Error: {str(e)}')

if __name__ == '__main__':
    test_buy_alert()
