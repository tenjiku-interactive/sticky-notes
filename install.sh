#!/usr/bin/env bash
set -e

# Replace with your server URL (e.g., http://192.168.1.50:8000/stickynotes-portable.py)
# or your GitHub raw file URL:
APP_URL="https://raw.githubusercontent.com/<YOUR_USERNAME>/<YOUR_REPO>/main/stickynotes-portable.py"

TMP_SCRIPT=$(mktemp /tmp/stickynotes.XXXXXX.py)

# 1. Check that Ubuntu's GTK3 Python bindings exist
if ! python3 -c "import gi; gi.require_version('Gtk', '3.0')" 2>/dev/null; then
    echo "Error: GTK3 Python bindings missing. Run: sudo apt install -y python3-gi gir1.2-gtk-3.0"
    exit 1
fi

# 2. Download the script
echo "Downloading Sticky Notes..."
if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$APP_URL" -o "$TMP_SCRIPT"
elif command -v wget >/dev/null 2>&1; then
    wget -qO "$TMP_SCRIPT" "$APP_URL"
else
    echo "Error: Neither curl nor wget is installed."
    exit 1
fi

# 3. Trigger your built-in installer and clean up
python3 "$TMP_SCRIPT" --install
rm -f "$TMP_SCRIPT"
