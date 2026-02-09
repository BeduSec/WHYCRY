#!/usr/bin/env python3
# WHYCRY Main Launcher
# BeduSec Advanced C2 Framework

import os
import sys
import argparse
import logging
from colorama import init, Fore, Style
import subprocess
import threading
import time

init(autoreset=True)

def print_banner():
    banner = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════════════════════════╗
║                                                                                  ║
║    ██╗    ██╗██╗  ██╗██╗   ██╗ ██████╗██████╗ ██╗   ██╗                         ║
║    ██║    ██║╚██╗██╔╝╚██╗ ██╔╝██╔════╝██╔══██╗╚██╗ ██╔╝                         ║
║    ██║ █╗ ██║ ╚███╔╝  ╚████╔╝ ██║     ██████╔╝ ╚████╔╝                          ║
║    ██║███╗██║ ██╔██╗   ╚██╔╝  ██║     ██╔══██╗  ╚██╔╝                           ║
║    ╚███╔███╔╝██╔╝ ██╗   ██║   ╚██████╗██║  ██║   ██║                            ║
║     ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝   ╚═╝                            ║
║                                                                                  ║
║    {Fore.YELLOW}Advanced WhatsApp C2 Framework v5.0 - BeduSec Tactical Operations{Fore.CYAN}         ║
║    {Fore.WHITE}Quantum Steganography • Cross-Platform • Undetectable • Real-Time C2{Fore.CYAN}       ║
║                                                                                  ║
╚══════════════════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(banner)

def check_dependencies():
    """Check and install required dependencies"""
    print(f"{Fore.YELLOW}[*] Checking dependencies...{Style.RESET_ALL}")
    
    required = [
        'selenium', 'Flask', 'Pillow', 'cryptography',
        'aiohttp', 'websockets', 'colorama', 'numpy'
    ]
    
    missing = []
    for dep in required:
        try:
            __import__(dep.replace('-', '_'))
        except ImportError:
            missing.append(dep)
    
    if missing:
        print(f"{Fore.RED}[-] Missing dependencies: {', '.join(missing)}{Style.RESET_ALL}")
        choice = input(f"{Fore.YELLOW}[?] Install missing dependencies? (y/n): {Style.RESET_ALL}").lower()
        if choice == 'y':
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing)
            print(f"{Fore.GREEN}[+] Dependencies installed successfully{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}[-] Cannot proceed without dependencies{Style.RESET_ALL}")
            sys.exit(1)
    
    print(f"{Fore.GREEN}[+] All dependencies satisfied{Style.RESET_ALL}")

def setup_directories():
    """Create necessary directories"""
    directories = [
        'logs',
        'storage/uploads',
        'storage/stego',
        'storage/payloads',
        'static/css',
        'static/js',
        'static/img',
        'static/qr'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print(f"{Fore.GREEN}[+] Directory structure created{Style.RESET_ALL}")

def start_web_interface():
    """Start the web dashboard"""
    print(f"{Fore.YELLOW}[*] Starting web interface...{Style.RESET_ALL}")
    
    # Import and run the web dashboard
    sys.path.append('web')
    from dashboard import app, socketio
    
    def run_flask():
        socketio.run(app, 
                    host='0.0.0.0', 
                    port=5000, 
                    debug=False, 
                    allow_unsafe_werkzeug=True)
    
    web_thread = threading.Thread(target=run_flask, daemon=True)
    web_thread.start()
    
    time.sleep(2)  # Give Flask time to start
    
    print(f"{Fore.GREEN}[+] Web interface running at: http://127.0.0.1:5000{Style.RESET_ALL}")
    print(f"{Fore.GREEN}[+] Default credentials: admin / whycry_master_2024{Style.RESET_ALL}")
    
    return web_thread

def start_cli_interface():
    """Start command-line interface"""
    print(f"{Fore.YELLOW}[*] Starting CLI interface...{Style.RESET_ALL}")
    
    from core.cli_interface import WHYCRYCLI
    import asyncio
    
    cli = WHYCRYCLI()
    
    def run_cli():
        asyncio.run(cli.run())
    
    cli_thread = threading.Thread(target=run_cli, daemon=True)
    cli_thread.start()
    
    print(f"{Fore.GREEN}[+] CLI interface ready{Style.RESET_ALL}")
    return cli_thread

def main():
    parser = argparse.ArgumentParser(description='WHYCRY Advanced C2 Framework')
    parser.add_argument('--mode', choices=['web', 'cli', 'hybrid'], default='hybrid',
                       help='Operation mode: web, cli, or hybrid (both)')
    parser.add_argument('--port', type=int, default=5000,
                       help='Web interface port (default: 5000)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode')
    
    args = parser.parse_args()
    
    print_banner()
    
    # Setup
    check_dependencies()
    setup_directories()
    
    threads = []
    
    if args.mode in ['web', 'hybrid']:
        web_thread = start_web_interface()
        threads.append(web_thread)
    
    if args.mode in ['cli', 'hybrid']:
        cli_thread = start_cli_interface()
        threads.append(cli_thread)
    
    print(f"\n{Fore.CYAN}[*] WHYCRY Framework initialized successfully!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}[*] Mode: {args.mode.upper()}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}[*] Press Ctrl+C to exit{Style.RESET_ALL}")
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[*] Shutting down WHYCRY...{Style.RESET_ALL}")
        sys.exit(0)

if __name__ == "__main__":
    main()
