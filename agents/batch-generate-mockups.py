#!/usr/bin/env python3
"""
Batch Church Mockup Generator for 98 UMC Churches Campaign
Generates mockups for multiple churches
"""

import subprocess
import sys

# Sample churches from the 98 UMC regional network
# Mix of styles based on church demographics

CHURCHES = [
    # Urban / Large - Contemporary style
    {"name": "Atlanta First United Methodist Church", "style": "contemporary"},
    {"name": "Peachtree Road UMC", "style": "contemporary"},
    {"name": "Northside Drive Baptist UMC", "style": "modern"},
    
    # Suburban / Medium - Modern style
    {"name": "Sandy Springs UMC", "style": "modern"},
    {"name": "Dunwoody United Methodist Church", "style": "modern"},
    {"name": "East Cobb UMC", "style": "modern"},
    {"name": "Mt. Bethel UMC", "style": "modern"},
    {"name": "Johnson Ferry UMC", "style": "modern"},
    
    # Traditional / Historic - Traditional style
    {"name": "Decatur First UMC", "style": "traditional"},
    {"name": "St. Mark UMC Atlanta", "style": "traditional"},
    {"name": "Grace United Methodist Church", "style": "traditional"},
    {"name": "Central UMC", "style": "traditional"},
    
    # Community / Smaller - Mix
    {"name": "River of Life UMC", "style": "contemporary"},
    {"name": "New Hope UMC", "style": "modern"},
    {"name": "Faith Community UMC", "style": "modern"},
    {"name": "Cornerstone UMC", "style": "contemporary"},
]

def main():
    print("🎨 Generating Church Website Mockups")
    print("=" * 50)
    
    generated = []
    
    for church in CHURCHES:
        print(f"\nGenerating {church['style']} mockup for: {church['name']}")
        
        result = subprocess.run([
            sys.executable, 
            'church-mockup-generator.py',
            church['name'],
            church['style']
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"  ✅ {result.stdout.strip().split(chr(10))[0]}")
            generated.append({
                'name': church['name'],
                'style': church['style'],
                'file': f"{church['name'].replace(' ', '-').lower()}-{church['style']}.html"
            })
        else:
            print(f"  ❌ Error: {result.stderr}")
    
    print("\n" + "=" * 50)
    print(f"✅ Generated {len(generated)} mockups")
    print("\nGenerated files:")
    for g in generated:
        print(f"  • {g['file']}")
    
    # Create summary
    with open('batch-mockup-summary.txt', 'w') as f:
        f.write("Church Website Mockup Batch - Generated\n")
        f.write("=" * 50 + "\n\n")
        for g in generated:
            f.write(f"{g['name']}\n")
            f.write(f"  Style: {g['style'].title()}\n")
            f.write(f"  File: {g['file']}\n\n")
    
    print("\n📄 Summary saved to: batch-mockup-summary.txt")

if __name__ == '__main__':
    main()
