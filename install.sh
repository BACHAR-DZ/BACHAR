#!/data/data/com.termux/files/usr/bin/bash

clear
echo "Installing BACHAR..."

pkg update -y
pkg install python git -y

cd ~/BACHAR
chmod +x bachar.py

echo "BACHAR Installed Successfully!"
echo "Run: python bachar.py"
