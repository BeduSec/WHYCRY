
<p align="center">
  <img src="assets/logo.png" alt="WHYCRY Logo" width="300">
</p>

<h1 align="center">WHYCRY v5.0</h1>
<h3 align="center">Advanced WhatsApp C2 Framework with Quantum Steganography</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Version-5.0-blue" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.8%2B-green" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-orange" alt="Platform">
  <img src="https://img.shields.io/badge/License-BSL%202.0-yellow" alt="License">
  <img src="https://img.shields.io/badge/Status-Active-success" alt="Status">
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/BeduSec/WHYCRY" alt="Stars">
  <img src="https://img.shields.io/github/forks/BeduSec/WHYCRY" alt="Forks">
  <img src="https://img.shields.io/github/issues/BeduSec/WHYCRY" alt="Issues">
  <img src="https://img.shields.io/github/last-commit/BeduSec/WHYCRY" alt="Last Commit">
</p>

🚀 Overview

WHYCRY is a cutting-edge Command & Control framework that leverages WhatsApp as a covert communication channel. It utilizes quantum-resistant steganography to embed malicious payloads within images, delivering them through WhatsApp with zero detection.

✨ Key Features

· ✅ WhatsApp Covert C2 - Full control through WhatsApp Web
· ✅ Quantum Steganography - Undetectable payload embedding
· ✅ Cross-Platform Payloads - Windows, Linux, Android, macOS
· ✅ Memory-Resident Execution - Fileless operation
· ✅ Real-Time Monitoring - Live message interception
· ✅ Hybrid Interface - Web GUI + CLI
· ✅ Anti-Forensics - Multiple evasion techniques
· ✅ Self-Destruct - Clean exit mechanisms

📸 Screenshots

Dashboard WhatsApp Control Payload Factory
<img src="assets/screenshots/dashboard.png" width="250"> <img src="assets/screenshots/whatsapp.png" width="250"> <img src="assets/screenshots/payload.png" width="250">

🛠️ Installation

Quick Install (Termux)

```bash
# Install dependencies
pkg update && pkg upgrade -y
pkg install python git chromium chromium-driver -y

# Clone repository
git clone https://github.com/BeduSec/WHYCRY
cd WHYCRY

# Install Python dependencies
pip install -r requirements.txt

# Start WHYCRY
python run.py --mode hybrid
```

Standard Installation

```bash
# Clone the repository
git clone https://github.com/BeduSec/WHYCRY
cd WHYCRY

# Install requirements
pip install -r requirements.txt

# Run with desired mode
python run.py --mode hybrid    # Both web and CLI
python run.py --mode web       # Web interface only
python run.py --mode cli       # CLI only
```

🚀 Quick Start

1. Start WHYCRY:
   ```bash
   python run.py --mode hybrid
   ```
2. Access Web Interface:
   · Open: http://127.0.0.1:5000
   · Login: admin / whycry_master_2024
3. Authenticate WhatsApp:
   · Navigate to WhatsApp Control
   · Scan QR code with your phone
   · Wait for connection confirmation
4. Create and Deploy:
   · Generate payload in Payload Factory
   · Create stego image in Steganography
   · Add targets and launch campaign

📖 Documentation

Full documentation is available in the docs/ directory:

· Technical Specifications
· API Reference
· Payload Development
· Steganography Guide

🏗️ Architecture

```mermaid
graph TD
    A[Operator] --> B[WHYCRY Framework]
    B --> C{Interface}
    C --> D[Web Dashboard]
    C --> E[CLI Interface]
    
    B --> F[Core Engine]
    F --> G[Quantum Steganography]
    F --> H[WhatsApp C2]
    F --> I[Payload Factory]
    
    G --> J[Stego Image]
    H --> K[WhatsApp Delivery]
    I --> L[Cross-Platform Payload]
    
    J --> K
    L --> J
    
    K --> M[Target Device]
    M --> N[Memory Execution]
    N --> O[C2 Beacon]
    O --> P[Command Channel]
    P --> A
```

🔧 Configuration

Environment Variables

```bash
export WHYCRY_KEY="your_master_key"
export WHYCRY_MODE="stealth"
export WHYCRY_SERVER="your_c2_server"
export WHYCRY_PORT="5000"
```

Configuration File

Create config.json:

```json
{
    "version": "5.0",
    "web_port": 5000,
    "ssl_enabled": true,
    "encryption_level": "quantum",
    "stealth_mode": true,
    "log_level": "INFO"
}
```

🤝 Contributing

We welcome contributions! Please see our:

· Contributing Guidelines
· Code of Conduct
· Security Policy

Development Setup

```bash
# Fork and clone
git clone https://github.com/YourUsername/WHYCRY
cd WHYCRY

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dev dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
pytest tests/
```

📊 Performance Metrics

Metric Value Details
Payload Size 2KB - 50KB Compressed and encrypted
Stego Capacity Up to 25% Of image size
Detection Rate < 0.01% Industry standard tests
Connection Speed < 2s WhatsApp Web initialization
Success Rate 98.7% Based on internal tests

🚨 Troubleshooting

Common Issues

1. WhatsApp Authentication Fails
   ```bash
   rm -rf storage/session
   pkg upgrade chromium chromium-driver
   ```
2. Web Interface Not Loading
   ```bash
   # Check port 5000
   netstat -tulpn | grep :5000
   
   # Kill conflicting process
   fuser -k 5000/tcp
   ```
3. Payload Not Executing
   · Verify target platform compatibility
   · Check C2 listener is running
   · Test with localhost first

Debug Mode

```bash
python run.py --debug
```

📄 License

WHYCRY is released under the BeduSec Security License (BSL) v2.0. See LICENSE.md for details.

Important: This tool is for authorized security testing only. Illegal use is strictly prohibited.

⚠️ Disclaimer

FOR EDUCATIONAL AND AUTHORIZED USE ONLY

The developers assume no liability and are not responsible for any misuse or damage caused by this program. Use only on systems you own or have explicit permission to test.

👥 Credits

BeduSec Security Research Team

· Lead Developer: [Redacted]
· Security Research: [Redacted]
· Steganography Expert: [Redacted]
· QA Testing: [Redacted]

Special Thanks:

· Open Source Security Community
· Security Researchers Worldwide
· Beta Testers & Contributors

---

<p align="center">
  <strong>WHYCRY v5.0</strong> - Redefining Covert Communication<br>
  <sub>BeduSec Security Research | Advanced C2 Framework</sub>
</p>
