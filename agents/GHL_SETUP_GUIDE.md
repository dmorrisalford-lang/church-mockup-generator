# GHL API Key Setup Guide

## Step 1: Get Your GHL API Key

1. **Login to GoHighLevel**: https://app.gohighlevel.com/
2. **Go to Settings**: Click the gear icon (⚙️) in the left sidebar
3. **API Keys**: Scroll down to "API Keys" section
4. **Generate Key**: 
   - Click "Generate New API Key"
   - Name it: "Church Mockup Integration"
   - Copy the key (starts with `eyJ...`)

## Step 2: Create Custom Fields in GHL

1. **Go to Settings** → **Custom Fields**
2. **Create these fields**:
   
   | Field Name | Key | Type |
   |------------|-----|------|
   | Mockup URL | `mockup_url` | Text |
   | Mockup Generated | `mockup_generated_at` | Date |
   | Mockup Style | `mockup_style` | Text |

## Step 3: Create the Form

1. **Go to Forms** → **Create New Form**
2. **Add Fields**:
   - Church Name (Text) → map to `church_name`
   - Style Preference (Single Select) → options: modern, traditional, contemporary
   - Email (Email)
   - Phone (Phone)
3. **Set Webhook URL**:
   - Go to Form Settings
   - Webhook URL: `YOUR_TUNNEL_URL/webhook/ghl-mockup`

## Step 4: Create the Email Workflow

1. **Go to Automations** → **Create Workflow**
2. **Trigger**: Tag "mockup_generated" added
3. **Action 1**: Wait 10 seconds
4. **Action 2**: Send Email
   - Subject: "Your Church Website Mockup is Ready! 🎉"
   - Body:
   ```
   Hi {{contact.first_name}},
   
   Great news! Your custom church website mockup is ready.
   
   View it here: {{contact.mockup_url}}
   
   This mockup shows how {{contact.church_name}} could look with a modern redesign.
   
   Want to discuss making it real? Reply to this email or schedule a call:
   https://calendly.com/your-link
   
   Blessings,
   Dee
   MIHN Solutions
   ```

## Step 5: Run the Integration

```bash
cd /home/morris/.openclaw/workspace/agents

# Set your API key
export GHL_API_KEY="your-api-key-here"

# Start the full integration
./start-ghl-integration.sh
```

## Manual Testing (No Server Required)

If you just want to generate mockups without the webhook:

```bash
cd /home/morris/.openclaw/workspace/agents

# Generate a mockup
python3 church-mockup-generator.py "Your Church Name" modern

# This creates: your-church-name-modern.html
# Open in browser to view
```

## Troubleshooting

### "Authentication failed" in GHL
- Check your API key is correct
- Ensure key has "Contacts" write permissions

### "Upload failed" error
- Check that `mockups/` directory exists and is writable
- Verify `STATIC_BASE_URL` is set correctly

### Tunnel not connecting
- Check internet connection
- Try restarting: `pkill cloudflared && cloudflared tunnel --url http://localhost:8888`

## Files Reference

| File | Purpose |
|------|---------|
| `church-mockup-generator.py` | Generates HTML mockups |
| `ghl-webhook-server.py` | Receives GHL webhooks |
| `start-ghl-integration.sh` | Starts everything automatically |
| `mockups/` | Directory for generated HTML files |

## Quick Commands

```bash
# Test webhook locally
curl -X POST http://localhost:8888/webhook/ghl-mockup \
  -d "church_name=Test Church" \
  -d "style_preference=modern"

# View server logs
tail -f /tmp/webhook.log

# View tunnel logs  
tail -f /tmp/tunnel.log

# Kill all processes
pkill -f "ghl-webhook\|cloudflared"
```
