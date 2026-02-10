#!/bin/bash
# GHL Webhook Server - Quick Start Script
# This script sets up and runs the webhook handler for church mockup generation

cd "$(dirname "$0")"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 GHL Church Mockup Webhook Server${NC}"
echo ""

# Check dependencies
echo -e "${YELLOW}Checking dependencies...${NC}"
python3 --version > /dev/null 2>&1 || { echo -e "${RED}❌ Python 3 required${NC}"; exit 1; }
echo -e "${GREEN}✓ Python 3 found${NC}"

# Check if requests is installed
python3 -c "import requests" 2>/dev/null || {
    echo -e "${YELLOW}⚠️  Installing requests library...${NC}"
    pip3 install requests
}

# Configuration
echo ""
echo -e "${YELLOW}Configuration:${NC}"
echo "  GHL_API_KEY: ${GHL_API_KEY:-'(not set - set in GHL settings)'}")
echo "  GHL_LOCATION_ID: ${GHL_LOCATION_ID:-'DU0zfPYVSEsA6rjLvpiQ'}"
echo "  PORT: ${PORT:-'8080'}"
echo ""

# Create mockups directory if using local storage
mkdir -p /var/www/mockups 2>/dev/null || true

# Start server
echo -e "${GREEN}Starting server...${NC}"
echo ""
python3 ghl-webhook-server.py
