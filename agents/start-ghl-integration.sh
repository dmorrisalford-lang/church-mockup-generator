#!/bin/bash
# GHL Webhook Server - Full Setup with Static Hosting
# Run this script to start the complete integration

cd "$(dirname "$0")"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${GREEN}🚀 GHL Church Mockup Webhook Server${NC}"
echo ""

# Check if GHL_API_KEY is set
if [ -z "$GHL_API_KEY" ]; then
    echo -e "${YELLOW}⚠️  GHL_API_KEY not set${NC}"
    echo -e "${BLUE}To get your API key:${NC}"
    echo "  1. Go to https://app.gohighlevel.com/"
    echo "  2. Settings → API Keys"
    echo "  3. Generate new key or copy existing"
    echo ""
    read -p "Enter your GHL API Key (or press Enter to skip): " ghl_key
    if [ ! -z "$ghl_key" ]; then
        export GHL_API_KEY="$ghl_key"
        echo -e "${GREEN}✓ API Key set${NC}"
    else
        echo -e "${YELLOW}⚠️  Running without GHL API integration${NC}"
        echo "   (Mockups will generate but contacts won't be updated)"
    fi
    echo ""
fi

# Configuration
export PORT="${PORT:-8888}"
export STATIC_BASE_URL="${STATIC_BASE_URL:-https://your-domain.com/mockups}"
export GHL_LOCATION_ID="${GHL_LOCATION_ID:-DU0zfPYVSEsA6rjLvpiQ}"

# Create mockups directory
mkdir -p mockups

echo -e "${YELLOW}Configuration:${NC}"
echo "  Port: $PORT"
echo "  Mockups URL: $STATIC_BASE_URL"
echo "  GHL Location: $GHL_LOCATION_ID"
if [ ! -z "$GHL_API_KEY" ]; then
    echo "  GHL API: ✓ Configured"
else
    echo "  GHL API: ✗ Not configured"
fi
echo ""

# Start Cloudflare Tunnel in background
echo -e "${YELLOW}Starting Cloudflare Tunnel...${NC}"
nohup cloudflared tunnel --url http://localhost:$PORT > /tmp/tunnel.log 2>&1 &
TUNNEL_PID=$!

# Wait for tunnel to establish
sleep 5

# Extract tunnel URL
TUNNEL_URL=$(grep -o 'https://[^ ]*\.trycloudflare\.com' /tmp/tunnel.log | head -1)

if [ ! -z "$TUNNEL_URL" ]; then
    echo -e "${GREEN}✓ Tunnel active${NC}"
    echo -e "${BLUE}Public Webhook URL:${NC}"
    echo "  $TUNNEL_URL/webhook/ghl-mockup"
    echo ""
    echo -e "${BLUE}Test URLs:${NC}"
    echo "  Health: $TUNNEL_URL/health"
    echo "  Test:   $TUNNEL_URL/webhook/test"
    echo ""
else
    echo -e "${RED}✗ Tunnel failed to start${NC}"
    echo "Check /tmp/tunnel.log for errors"
    exit 1
fi

# Start webhook server
echo -e "${YELLOW}Starting Webhook Server...${NC}"
python3 ghl-webhook-server.py &
SERVER_PID=$!

# Wait for server
sleep 2

# Test health endpoint
if curl -s http://localhost:$PORT/health | grep -q "ok"; then
    echo -e "${GREEN}✓ Webhook server running on port $PORT${NC}"
else
    echo -e "${RED}✗ Server failed to start${NC}"
    kill $TUNNEL_PID 2>/dev/null
    exit 1
fi

echo ""
echo -e "${GREEN}🎉 Everything is running!${NC}"
echo ""
echo -e "${YELLOW}Quick Test:${NC}"
echo "curl -X POST $TUNNEL_URL/webhook/ghl-mockup \\"
echo "  -d \"church_name=Test Church\" \\"
echo "  -d \"style_preference=modern\""
echo ""
echo -e "${YELLOW}GHL Configuration:${NC}"
echo "  Webhook URL: $TUNNEL_URL/webhook/ghl-mockup"
echo "  Trigger: Form Submitted"
echo ""
echo "Press Ctrl+C to stop"

# Wait for interrupt
trap "kill $TUNNEL_PID $SERVER_PID 2>/dev/null; echo -e '\n${GREEN}👋 Stopped${NC}'; exit 0" INT
wait
