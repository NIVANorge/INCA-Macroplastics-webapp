#!/bin/bash
set -e

PACKAGE_DIR="$(cd "$(dirname "$0")" && pwd)"
INSTALL_DIR="$HOME/INCA-Macro-Local"
EXPECTED_SO="b1ab1566b5802597a78f43d0575e3526b27321b88657ad1fa2529af0fbbc26d1"

echo "=========================================="
echo " INCA-Macroplastics local setup"
echo "=========================================="

echo "[1/7] Preparing Ubuntu Python..."
sudo apt update
sudo apt install -y python3-venv

echo "[2/7] Installing INCA files..."
mkdir -p "$INSTALL_DIR"
rm -rf "$INSTALL_DIR/docs"
cp -a "$PACKAGE_DIR/docs" "$INSTALL_DIR/docs"

echo "[3/7] Verifying production Mobius model..."
MODEL="$INSTALL_DIR/docs/Mobius/Applications/IncaMacroplastics_soil/incamacroplastics_soil.so"
ACTUAL_SO="$(sha256sum "$MODEL" | awk '{print $1}')"

if [ "$ACTUAL_SO" != "$EXPECTED_SO" ]; then
    echo "ERROR: Wrong Mobius model binary."
    echo "Expected: $EXPECTED_SO"
    echo "Found:    $ACTUAL_SO"
    exit 1
fi

echo "Correct production Mobius model verified."

echo "[4/7] Creating isolated Python environment..."
rm -rf "$INSTALL_DIR/.venv"
python3 -m venv "$INSTALL_DIR/.venv"

echo "[5/7] Installing Python dependencies..."
"$INSTALL_DIR/.venv/bin/python" -m pip install --upgrade pip
"$INSTALL_DIR/.venv/bin/pip" install -r "$PACKAGE_DIR/requirements.txt"

echo "[6/7] Installing weather fallback cache..."
rm -rf "$INSTALL_DIR/weather_cache"
mkdir -p "$INSTALL_DIR/weather_cache"

if [ -d "$PACKAGE_DIR/weather_cache" ]; then
    cp -a "$PACKAGE_DIR/weather_cache/." "$INSTALL_DIR/weather_cache/"
fi

echo "[7/7] Creating local runtime files..."
mkdir -p "$INSTALL_DIR/user_data"
printf 'name\ttime\n' > "$INSTALL_DIR/usernames.dat"
printf 'name\ttime\n' > "$INSTALL_DIR/usernames_all.dat"

cp "$PACKAGE_DIR/run_inca.sh" "$INSTALL_DIR/run_inca.sh"
chmod +x "$INSTALL_DIR/run_inca.sh"

echo
echo "=========================================="
echo " INCA installation completed successfully"
echo "=========================================="
echo
echo "Start INCA with:"
echo "  ~/INCA-Macro-Local/run_inca.sh"
echo
