# GHL Church Mockup Webhook Integration

```
┌─────────────┐     ┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│   GHL Form  │────▶│  GHL Webhook │────▶│  Webhook Server  │────▶│ Mockup Gen   │
│  (Quiz)     │     │  (Your URL)  │     │  (This Script)   │     │ (Generator)  │
└─────────────┘     └──────────────┘     └──────────────────┘     └──────────────┘
                                                                              │
                                                                              ▼
┌─────────────┐     ┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│  GHL Email  │◀────│  GHL Contact │◀────│  Update Contact  │◀────│   Upload     │
│  (Mockup)   │     │  (Tag/Field) │     │  (API Call)      │     │ (Static Host)│
└─────────────┘     └──────────────┘     └──────────────────┘     └──────────────┘
```

## Quick Start

```bash
cd /home/morris/.openclaw/workspace/agents

# 1. Set your GHL API key
export GHL_API_KEY="your-api-key-here"

# 2. Start the webhook server
./run-ghl-webhook.sh

# Server runs on port 8080 by default
```

## GHL Configuration

### 1. Create Webhook in GHL

1. Go to **Settings** → **Integrations** → **Webhooks**
2. Add webhook URL: `http://your-server:8080/webhook/ghl-mockup`
3. Select trigger: **Form Submitted** or **Contact Created**

### 2. Create Custom Fields

Add these custom fields in GHL:
- `mockup_url` (Text)
- `mockup_generated_at` (Date)
- `mockup_style` (Text)

### 3. Create Form Fields

Your GHL form should collect:
- `church_name` (Text)
- `style_preference` (Single select: modern/traditional/contemporary)
- `contact_id` (auto-populated by GHL)

### 4. Create Workflow

Create email workflow triggered by tag `mockup_generated`:

```
Trigger: Tag "mockup_generated" added
Action 1: Wait 30 seconds
Action 2: Send email with:
  Subject: "Your Church Website Mockup is Ready"
  Body: "Hi {{contact.first_name}},
         
         Here's your custom mockup:
         {{contact.mockup_url}}
         
         Questions? Reply to this email."
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/webhook/ghl-mockup` | POST | Receives GHL lead data, generates mockup |
| `/webhook/test` | GET | Test server is running |
| `/health` | GET | Health check |

## Webhook Payload

GHL sends this data:

```json
{
  "church_name": "First UMC Atlanta",
  "style_preference": "modern",
  "contact_id": "ABC123",
  "workflow_id": "optional-trigger-id"
}
```

## Test Locally

```bash
# Test the webhook
curl -X POST http://localhost:8080/webhook/ghl-mockup \
  -d "church_name=Test Church" \
  -d "style_preference=modern" \
  -d "contact_id=12345"

# Response:
{
  "success": true,
  "church_name": "Test Church",
  "style": "modern",
  "mockup_url": "https://mockups.mihnowus.com/test-church-modern-20260210.html",
  "contact_id": "12345"
}
```

## Deployment Options

### Option 1: Local with ngrok (Quick)
```bash
# Terminal 1: Start webhook server
./run-ghl-webhook.sh

# Terminal 2: Expose to internet
ngrok http 8080

# Use ngrok URL in GHL webhook settings
```

### Option 2: Fly.io / Railway (Production)
```bash
# Deploy to Fly.io
fly launch
fly secrets set GHL_API_KEY=your-key
fly deploy
```

### Option 3: Your Server (VPS/Raspberry Pi)
```bash
# Use systemd service
sudo cp ghl-webhook.service /etc/systemd/system/
sudo systemctl enable ghl-webhook
sudo systemctl start ghl-webhook
```

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GHL_API_KEY` | Yes | - | GHL API key for contact updates |
| `GHL_LOCATION_ID` | No | `DU0zfPYVSEsA6rjLvpiQ` | Your GHL location |
| `PORT` | No | `8080` | Server port |
| `STATIC_BASE_URL` | No | `https://mockups.mihnowus.com` | Where mockups are served |
| `STATIC_UPLOAD_URL` | No | - | Optional: API endpoint for file uploads |

## File Upload Options

### Option A: Local Files (Simplest)
```bash
# Create web directory
mkdir -p /var/www/mockups

# Set STATIC_BASE_URL to your domain
export STATIC_BASE_URL="https://mockups.mihnowus.com"
```

### Option B: Cloudflare R2 / S3
```python
# Set STATIC_UPLOAD_URL to your upload endpoint
export STATIC_UPLOAD_URL="https://api.mihnowus.com/upload"
```

## Troubleshooting

### "Generator error"
- Check that `church-mockup-generator.py` exists in same directory
- Verify Python 3 is installed

### "Upload failed"
- Check `STATIC_BASE_URL` is set correctly
- Ensure write permissions to `/var/www/mockups`

### "GHL API error"
- Verify `GHL_API_KEY` is correct
- Check location ID matches your GHL account

## Next Steps

1. **Get GHL API Key:** Settings → API Keys
2. **Configure webhook:** Add URL to GHL
3. **Test flow:** Submit form → Check mockup → Verify email sent
4. **Go live:** Deploy webhook server
