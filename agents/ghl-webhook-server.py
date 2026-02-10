#!/usr/bin/env python3
"""
GHL Webhook Handler for Church Mockup Generator
Receives lead data from GHL, generates mockup, uploads to static host, updates contact

Environment Variables:
  GHL_API_KEY - Your GoHighLevel API key
  GHL_LOCATION_ID - GHL location ID
  STATIC_UPLOAD_URL - Optional endpoint to upload HTML files
  STATIC_BASE_URL - Base URL where mockups are served
"""

import os
import sys
import json
import re
import subprocess
import tempfile
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

# GHL Configuration
GHL_API_KEY = os.getenv('GHL_API_KEY', '')
GHL_LOCATION_ID = os.getenv('GHL_LOCATION_ID', 'DU0zfPYVSEsA6rjLvpiQ')
STATIC_BASE_URL = os.getenv('STATIC_BASE_URL', 'https://mockups.mihnowus.com')
STATIC_UPLOAD_URL = os.getenv('STATIC_UPLOAD_URL', '')

# Local storage path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MOCKUPS_DIR = os.path.join(SCRIPT_DIR, 'mockups')
os.makedirs(MOCKUPS_DIR, exist_ok=True)

def slugify(name):
    return re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '-').lower()

def generate_mockup(church_name, style='modern'):
    """Call the church mockup generator and return HTML content"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    generator_path = os.path.join(script_dir, 'church-mockup-generator.py')
    
    # Create temp file for output
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
        temp_path = f.name
    
    try:
        # Run generator
        result = subprocess.run([
            sys.executable, generator_path,
            church_name,
            style,
            '--output', temp_path
        ], capture_output=True, text=True, cwd=script_dir)
        
        if result.returncode != 0:
            return None, f"Generator error: {result.stderr}"
        
        # Read generated HTML
        with open(temp_path, 'r') as f:
            html_content = f.read()
        
        return html_content, None
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)

def upload_mockup(filename, html_content):
    """
    Upload mockup to static hosting
    Returns: (url, error)
    """
    # Option 1: Upload to S3/R2 via API
    if STATIC_UPLOAD_URL:
        import requests
        files = {'file': (filename, html_content, 'text/html')}
        resp = requests.post(STATIC_UPLOAD_URL, files=files, timeout=30)
        if resp.status_code == 200:
            return resp.json().get('url'), None
        return None, f"Upload failed: {resp.status_code}"
    
    # Option 2: Save locally in mockups directory
    filepath = os.path.join(MOCKUPS_DIR, filename)
    with open(filepath, 'w') as f:
        f.write(html_content)
    return f"{STATIC_BASE_URL}/{filename}", None

def update_ghl_contact(contact_id, mockup_url, church_name, style):
    """
    Update GHL contact with mockup URL and tag
    """
    if not GHL_API_KEY:
        return False, "GHL_API_KEY not configured"
    
    import requests
    
    headers = {
        'Authorization': f'Bearer {GHL_API_KEY}',
        'Content-Type': 'application/json'
    }
    
    # Update custom fields
    update_data = {
        'customFields': [
            {'key': 'mockup_url', 'value': mockup_url},
            {'key': 'mockup_generated_at', 'value': datetime.now().isoformat()},
            {'key': 'mockup_style', 'value': style}
        ],
        'tags': ['mockup_generated', f'style_{style}']
    }
    
    url = f'https://rest.gohighlevel.com/v1/contacts/{contact_id}'
    resp = requests.put(url, headers=headers, json=update_data, timeout=30)
    
    if resp.status_code in [200, 201]:
        return True, None
    return False, f"GHL API error: {resp.status_code} - {resp.text}"

def trigger_ghl_workflow(contact_id, workflow_id):
    """
    Trigger GHL workflow (e.g., send 'mockup ready' email)
    """
    if not GHL_API_KEY:
        return False
    
    import requests
    
    headers = {'Authorization': f'Bearer {GHL_API_KEY}'}
    url = f'https://rest.gohighlevel.com/v1/contacts/{contact_id}/campaigns/{workflow_id}'
    
    resp = requests.post(url, headers=headers, timeout=30)
    return resp.status_code in [200, 201]

class WebhookHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Suppress default logging
        pass
    
    def do_POST(self):
        parsed = urlparse(self.path)
        
        if parsed.path == '/webhook/ghl-mockup':
            self.handle_ghl_webhook()
        elif parsed.path == '/webhook/test':
            self.handle_test()
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_GET(self):
        parsed = urlparse(self.path)
        
        if parsed.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'ok'}).encode())
        elif parsed.path.startswith('/mockups/'):
            # Serve static mockup files
            filename = parsed.path.replace('/mockups/', '', 1)
            filepath = os.path.join(MOCKUPS_DIR, filename)
            
            # Security: prevent directory traversal
            if '..' in filename or not os.path.exists(filepath):
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Not found')
                return
            
            try:
                with open(filepath, 'r') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(content.encode())
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(f'Error: {str(e)}'.encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def handle_ghl_webhook(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        
        try:
            # Parse GHL webhook data
            # GHL sends form-encoded or JSON depending on configuration
            if self.headers.get('Content-Type', '').startswith('application/json'):
                data = json.loads(post_data)
            else:
                data = parse_qs(post_data)
                data = {k: v[0] if len(v) == 1 else v for k, v in data.items()}
        except Exception as e:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(json.dumps({'error': f'Parse error: {str(e)}'}).encode())
            return
        
        # Extract fields from GHL payload
        # Field names depend on your GHL form configuration
        church_name = data.get('church_name') or data.get('Church Name') or data.get('contact_name', 'Unknown Church')
        style = data.get('style_preference', 'modern').lower()
        contact_id = data.get('contact_id') or data.get('id')
        workflow_id = data.get('workflow_id', '')  # Optional: workflow to trigger after
        
        # Validate style
        valid_styles = ['modern', 'traditional', 'contemporary']
        if style not in valid_styles:
            style = 'modern'
        
        print(f"[WEBHOOK] Generating {style} mockup for: {church_name}")
        
        # Generate mockup
        html_content, error = generate_mockup(church_name, style)
        if error:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': error}).encode())
            return
        
        # Upload mockup
        filename = f"{slugify(church_name)}-{style}-{datetime.now().strftime('%Y%m%d')}.html"
        mockup_url, error = upload_mockup(filename, html_content)
        if error:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': error}).encode())
            return
        
        print(f"[WEBHOOK] Mockup uploaded: {mockup_url}")
        
        # Update GHL contact
        if contact_id:
            success, error = update_ghl_contact(contact_id, mockup_url, church_name, style)
            if success:
                print(f"[WEBHOOK] GHL contact {contact_id} updated")
                
                # Optionally trigger workflow
                if workflow_id:
                    trigger_ghl_workflow(contact_id, workflow_id)
                    print(f"[WEBHOOK] Workflow {workflow_id} triggered")
            else:
                print(f"[WEBHOOK] GHL update failed: {error}")
        
        # Response
        result = {
            'success': True,
            'church_name': church_name,
            'style': style,
            'mockup_url': mockup_url,
            'contact_id': contact_id
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(result, indent=2).encode())
    
    def handle_test(self):
        """Test endpoint"""
        result = {
            'status': 'webhook server running',
            'endpoints': {
                'POST /webhook/ghl-mockup': 'Generate mockup from GHL lead',
                'GET /health': 'Health check'
            },
            'config': {
                'ghl_location_id': GHL_LOCATION_ID,
                'static_base_url': STATIC_BASE_URL,
                'static_upload_configured': bool(STATIC_UPLOAD_URL)
            }
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(result, indent=2).encode())

def main():
    port = int(os.getenv('PORT', 8080))
    server = HTTPServer(('0.0.0.0', port), WebhookHandler)
    print(f"🚀 GHL Webhook Server running on port {port}")
    print(f"   POST http://localhost:{port}/webhook/ghl-mockup")
    print(f"   GET  http://localhost:{port}/health")
    print(f"\n   Test: curl http://localhost:{port}/webhook/test")
    print(f"\n   Generate: curl -X POST http://localhost:{port}/webhook/ghl-mockup \\")
    print(f'     -d "church_name=Test Church" -d "style_preference=modern" -d "contact_id=12345"')
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        server.shutdown()

if __name__ == '__main__':
    main()
