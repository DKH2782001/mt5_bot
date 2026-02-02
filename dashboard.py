"""
Dashboard Monitor TradingView Alerts
Hiển thị trạng thái bot và lịch sử alert realtime
"""
import requests
import time
import os
import sys
from datetime import datetime
from colorama import Fore, Back, Style, init

# Khởi tạo colorama cho Windows
init(autoreset=True)

class AlertDashboard:
    def __init__(self, webhook_url="http://localhost:80"):
        self.webhook_url = webhook_url
        self.base_url = webhook_url.replace('/alert', '')
        self.refresh_interval = 5  # seconds
        
    def clear_screen(self):
        """Xóa màn hình"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """In header"""
        self.clear_screen()
        print(Fore.CYAN + "="*80)
        print(Fore.CYAN + " 🤖 TradingView Alert Dashboard")
        print(Fore.CYAN + "="*80)
    
    def get_status(self):
        """Lấy trạng thái bot"""
        try:
            response = requests.get(
                f"{self.base_url}/status",
                timeout=5
            )
            return response.json() if response.status_code == 200 else None
        except:
            return None
    
    def get_history(self, limit=10):
        """Lấy lịch sử alert"""
        try:
            response = requests.get(
                f"{self.base_url}/history?limit={limit}",
                timeout=5
            )
            return response.json() if response.status_code == 200 else None
        except:
            return None
    
    def get_stats(self):
        """Lấy thống kê"""
        try:
            response = requests.get(
                f"{self.base_url}/stats",
                timeout=5
            )
            return response.json() if response.status_code == 200 else None
        except:
            return None
    
    def print_status_panel(self, status):
        """In panel trạng thái"""
        if not status:
            print(Fore.RED + "\n❌ Cannot connect to bot")
            print(Fore.RED + f"   Ensure bot is running: python main.py")
            return
        
        connected = status.get('connected')
        status_color = Fore.GREEN if connected else Fore.RED
        
        print(Fore.CYAN + "\n📊 BOT STATUS")
        print(Fore.CYAN + "-" * 80)
        
        print(f"Status: {status_color}{'🟢 CONNECTED' if connected else '🔴 DISCONNECTED'}")
        print(f"Symbol: {Fore.YELLOW}{status.get('symbol')}")
        print(f"Lot Size: {Fore.YELLOW}{status.get('lot_size')}")
        print(f"Stop Loss: {Fore.YELLOW}{status.get('stop_loss')} pips")
        print(f"Take Profit: {Fore.YELLOW}{status.get('take_profit')} pips")
        print(f"Open Positions: {Fore.YELLOW}{status.get('open_positions')}")
        
        if 'account' in status and status['account']:
            acc = status['account']
            print(Fore.CYAN + "\n💰 ACCOUNT INFO")
            print(Fore.CYAN + "-" * 80)
            print(f"Balance: {Fore.GREEN}${acc.get('balance', 0):,.2f}")
            print(f"Equity: {Fore.GREEN}${acc.get('equity', 0):,.2f}")
            print(f"Profit/Loss: {Fore.YELLOW}${acc.get('profit', 0):,.2f}")
    
    def print_stats_panel(self, stats):
        """In panel thống kê"""
        if not stats:
            return
        
        print(Fore.CYAN + "\n📈 STATISTICS")
        print(Fore.CYAN + "-" * 80)
        
        print(f"Total Alerts: {Fore.YELLOW}{stats.get('total_alerts', 0)}")
        print(f"Executed: {Fore.GREEN}{stats.get('executed', 0)}")
        print(f"Failed: {Fore.RED}{stats.get('failed', 0)}")
        print(f"Pending: {Fore.YELLOW}{stats.get('pending', 0)}")
        print(f"Success Rate: {Fore.GREEN}{stats.get('success_rate', '0%')}")
    
    def print_history_panel(self, history_data):
        """In panel lịch sử"""
        if not history_data or not history_data.get('history'):
            print(Fore.CYAN + "\n📜 ALERT HISTORY")
            print(Fore.CYAN + "-" * 80)
            print(Fore.YELLOW + "No alerts yet")
            return
        
        print(Fore.CYAN + "\n📜 RECENT ALERTS (Last 10)")
        print(Fore.CYAN + "-" * 80)
        print(f"{'#':<3} {'Time':<20} {'Action':<10} {'Symbol':<10} {'Status':<12} {'Lot Size':<10}")
        print(Fore.CYAN + "-" * 80)
        
        history = history_data.get('history', [])
        for i, alert in enumerate(history[-10:], 1):
            timestamp = alert.get('timestamp', 'N/A')[-8:]  # Lấy giờ:phút:giây
            action = alert.get('data', {}).get('action', 'N/A')
            symbol = alert.get('data', {}).get('symbol', 'N/A')
            status = alert.get('status', 'N/A')
            lot_size = alert.get('data', {}).get('lot_size', 'N/A')
            
            # Color status
            if status == 'executed':
                status_color = Fore.GREEN
            elif status == 'failed':
                status_color = Fore.RED
            elif status == 'received':
                status_color = Fore.YELLOW
            else:
                status_color = Fore.WHITE
            
            print(f"{i:<3} {timestamp:<20} {action:<10} {symbol:<10} {status_color}{status:<12}{Fore.WHITE} {lot_size:<10}")
    
    def print_footer(self):
        """In footer"""
        print(Fore.CYAN + "\n" + "="*80)
        print(Fore.CYAN + f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Refresh every {self.refresh_interval}s | Press Ctrl+C to exit")
        print(Fore.CYAN + "="*80)
    
    def run(self):
        """Chạy dashboard"""
        try:
            while True:
                self.print_header()
                
                status = self.get_status()
                stats = self.get_stats()
                history = self.get_history(10)
                
                self.print_status_panel(status)
                
                if stats:
                    self.print_stats_panel(stats)
                
                self.print_history_panel(history)
                
                self.print_footer()
                
                # Chờ trước khi refresh
                for i in range(self.refresh_interval):
                    time.sleep(1)
                    # Nếu user nhấn Ctrl+C, sẽ exit từ sleep
        
        except KeyboardInterrupt:
            self.clear_screen()
            print(Fore.GREEN + "\n✅ Dashboard stopped")
            print(Fore.YELLOW + "   Thank you for using TradingView Alert Dashboard!")
        except Exception as e:
            print(Fore.RED + f"\n❌ Error: {str(e)}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='TradingView Alert Dashboard',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python dashboard.py                    # Local bot
    python dashboard.py --url http://192.168.1.100:80
  python dashboard.py --interval 10      # Refresh every 10s
        """
    )
    
    parser.add_argument(
        '--url',
        default='http://localhost:80',
        help='Webhook URL (default: http://localhost:80)'
    )
    
    parser.add_argument(
        '--interval',
        type=int,
        default=5,
        help='Refresh interval in seconds (default: 5)'
    )
    
    args = parser.parse_args()
    
    dashboard = AlertDashboard(webhook_url=args.url)
    dashboard.refresh_interval = args.interval
    
    print(Fore.CYAN + "\n🚀 Starting TradingView Alert Dashboard...")
    print(Fore.YELLOW + f"   Connecting to: {args.url}")
    time.sleep(2)
    
    dashboard.run()

if __name__ == "__main__":
    main()
