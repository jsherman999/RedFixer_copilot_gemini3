#!/bin/bash
set -e

echo "Installing RedFixer on RHEL9..."

# 1. Install System Dependencies
echo "Installing system dependencies..."
sudo dnf install -y python3-pip python3-devel gcc openssl-devel

# 2. Setup Backend
echo "Setting up Python environment..."
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt

# 3. Setup Frontend (Assuming Node is installed, or skip if using pre-built)
if command -v npm &> /dev/null; then
    echo "Building Frontend..."
    cd frontend
    npm install
    npm run build
    cd ..
    # Move build to backend static folder
    mkdir -p backend/static
    cp -r frontend/dist/* backend/static/
else
    echo "Node.js not found. Skipping frontend build. You may need to build it manually."
fi

# 4. Create Systemd Service
echo "Creating Systemd Service..."
cat <<EOF | sudo tee /etc/systemd/system/redfixer.service
[Unit]
Description=RedFixer API Service
After=network.target

[Service]
User=$USER
WorkingDirectory=$(pwd)/backend
ExecStart=$(pwd)/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
# sudo systemctl enable --now redfixer

echo "Installation Complete!"
echo "To start the service: sudo systemctl start redfixer"
echo "Or run manually: cd backend && ../venv/bin/uvicorn app.main:app --reload"
