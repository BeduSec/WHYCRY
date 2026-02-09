#!/bin/bash
# WHYCRY Installation Script
# BeduSec Advanced C2 Framework

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   WHYCRY v5.0 - Advanced WhatsApp C2 Framework            ║"
echo "║   Installation Script - BeduSec Tactical Operations       ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if running as root
if [ "$EUID" -eq 0 ]; then
    echo "[-] Do not run as root! Running as root can cause issues."
    exit 1
fi

# Check if Termux
if [ -d "/data/data/com.termux" ]; then
    echo "[+] Termux environment detected"
    IS_TERMUX=true
else
    IS_TERMUX=false
fi

echo "[*] Starting installation..."

# Update packages
echo "[*] Updating package lists..."
if [ "$IS_TERMUX" = true ]; then
    pkg update -y && pkg upgrade -y
else
    sudo apt-get update -y
fi

# Install Python
echo "[*] Installing Python..."
if [ "$IS_TERMUX" = true ]; then
    pkg install python python-pip -y
else
    sudo apt-get install python3 python3-pip python3-venv -y
fi

# Install system dependencies
echo "[*] Installing system dependencies..."
if [ "$IS_TERMUX" = true ]; then
    pkg install git wget curl nodejs ffmpeg -y
    pkg install libjpeg-turbo libpng libwebp -y
    pkg install chromium chromium-driver -y
else
    sudo apt-get install git wget curl nodejs ffmpeg -y
    sudo apt-get install libjpeg-dev libpng-dev libwebp-dev -y
    sudo apt-get install chromium-browser chromium-chromedriver -y
fi

# Create virtual environment
echo "[*] Setting up Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
echo "[*] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Additional packages that might be needed
pip install undetected-chromedriver
pip install pyautogui
pip install opencv-python
pip install qrcode
pip install psutil

# Create necessary directories
echo "[*] Creating directory structure..."
mkdir -p WHYCRY/{core,c2,web,payloads,storage,logs}
mkdir -p WHYCRY/static/{css,js,img,qr}
mkdir -p WHYCRY/storage/{uploads,stego,payloads}

# Copy files to WHYCRY directory
echo "[*] Setting up project structure..."
cp *.py WHYCRY/
cp -r core/ WHYCRY/
cp -r web/ WHYCRY/
cp requirements.txt WHYCRY/
cp install.sh WHYCRY/
cp run.py WHYCRY/

# Create SSL certificates for HTTPS
echo "[*] Creating SSL certificates..."
mkdir -p WHYCRY/ssl
cd WHYCRY/ssl
openssl req -newkey rsa:2048 -nodes -keyout key.pem -x509 -days 365 -out cert.pem -subj "/C=US/ST=State/L=City/O=BeduSec/CN=whycry.local"
cd ../..

# Set permissions
echo "[*] Setting permissions..."
chmod +x WHYCRY/run.py
chmod +x WHYCRY/install.sh
chmod +x WHYCRY/core/*.py
chmod +x WHYCRY/web/*.py

# Create startup script
cat > start_whycry << 'EOD'
#!/bin/bash
cd "$(dirname "$0")/WHYCRY"
source venv/bin/activate
python run.py --mode hybrid
EOD

chmod +x start_whycry

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   INSTALLATION COMPLETE!                                  ║"
echo "╠════════════════════════════════════════════════════════════╣"
echo "║                                                           ║"
echo "║   To start WHYCRY:                                        ║"
echo "║   ./start_whycry                                          ║"
echo "║                                                           ║"
echo "║   Web Interface: http://127.0.0.1:5000                    ║"
echo "║   Default Credentials: admin / whycry_master_2024         ║"
echo "║                                                           ║"
echo "║   CLI Mode: python run.py --mode cli                      ║"
echo "║   Web Mode: python run.py --mode web                      ║"
echo "║   Hybrid Mode: python run.py --mode hybrid                ║"
echo "║                                                           ║"
echo "║   IMPORTANT:                                              ║"
echo "║   1. First run 'whatsapp auth' in CLI                     ║"
echo "║   2. Scan QR code with your phone                        ║"
echo "║   3. Use web interface for full control                  ║"
echo "║                                                           ║"
echo "║   Security Notice:                                        ║"
echo "║   This tool is for educational and authorized             ║"
echo "║   penetration testing only. Use responsibly.             ║"
echo "║                                                           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Ask to start WHYCRY
read -p "[?] Start WHYCRY now? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    cd WHYCRY
    source venv/bin/activate
    python run.py --mode hybrid
fi
