# WiFi QR Code Generator

A simple Python tool that generates QR codes for WiFi networks, making it easy to share WiFi access with guests.

## Setup

1. Edit the WiFi details in `main.py`:
   - Change `ssid = "XXXXXX"` to your WiFi network name
   - Change `password = "XXXXXX"` to your WiFi password

2. Run the setup script:
```bash
chmod +x start.sh
./start.sh
```

## What it does

- Generates a QR code for your WiFi network
- Saves the QR code as `wifi.png`
- Guests can scan the QR code to automatically connect to WiFi

## Requirements

- Python 3.6+
