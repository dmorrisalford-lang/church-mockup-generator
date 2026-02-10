#!/usr/bin/env python3
"""
Church Website Mockup Generator for MIHN
Generates 3 styles of church websites: Modern, Traditional, Contemporary
Usage: python3 church-mockup-generator.py "Church Name" [modern|traditional|contemporary]
"""

import sys
import re
from datetime import datetime

def slugify(name):
    return re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '-').lower()

def generate_modern(church_name):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{church_name}</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>body{{font-family:'Inter',sans-serif}}</style>
</head><body class="bg-white text-gray-900">
<nav class="fixed w-full bg-white/95 border-b z-50">
  <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
    <span class="text-xl font-bold">{church_name}</span>
    <div class="hidden md:flex space-x-6">
      <a href="#about" class="text-gray-600 hover:text-gray-900">About</a>
      <a href="#services" class="text-gray-600 hover:text-gray-900">Services</a>
      <a href="#contact" class="text-gray-600 hover:text-gray-900">Contact</a>
    </div>
    <a href="#services" class="bg-gray-900 text-white px-6 py-2 rounded-full">Join Us</a>
  </div>
</nav>
<section class="min-h-screen flex items-center justify-center bg-gradient-to-br from-gray-900 to-gray-700 text-white pt-20">
  <div class="text-center px-4">
    <h1 class="text-5xl md:text-7xl font-bold mb-6">Welcome to<br>{church_name}</h1>
    <p class="text-xl mb-8 max-w-2xl mx-auto">A community of faith, hope, and love where everyone belongs</p>
    <div class="flex gap-4 justify-center">
      <a href="#services" class="bg-white text-gray-900 px-8 py-4 rounded-full font-semibold">Join Us Sunday</a>
      <a href="#about" class="border-2 border-white px-8 py-4 rounded-full">Learn More</a>
    </div>
  </div>
</section>
<section id="about" class="py-20 max-w-6xl mx-auto px-4">
  <div class="grid md:grid-cols-2 gap-12 items-center">
    <div>
      <span class="text-blue-600 font-semibold">About Us</span>
      <h2 class="text-4xl font-bold mt-2 mb-4">Discover Your Purpose</h2>
      <p class="text-gray-600 mb-4">At {church_name}, we believe everyone deserves a place to belong. For over 50 years, we have been a beacon of hope in our community.</p>
      <div class="flex gap-8 mt-6">
        <div><p class="text-3xl font-bold">50+</p><p class="text-gray-500">Years</p></div>
        <div><p class="text-3xl font-bold">500+</p><p class="text-gray-500">Members</p></div>
        <div><p class="text-3xl font-bold">20+</p><p class="text-gray-500">Ministries</p></div>
      </div>
    </div>
    <div class="bg-gray-200 rounded-2xl h-80 flex items-center justify-center text-gray-400">
      [Church Photo]
    </div>
  </div>
</section>
<section id="services" class="py-20 bg-gray-50">
  <div class="max-w-6xl mx-auto px-4">
    <div class="text-center mb-12">
      <h2 class="text-4xl font-bold mb-4">Worship With Us</h2>
      <p class="text-gray-600">Find a service that fits your schedule</p>
    </div>
    <div class="grid md:grid-cols-3 gap-6">
      <div class="bg-white p-8 rounded-2xl shadow-sm">
        <h3 class="text-xl font-bold mb-2">Traditional</h3>
        <p class="text-gray-500 mb-4">Sundays 8:00 AM</p>
        <p class="text-gray-600">Classic hymns and liturgy</p>
      </div>
      <div class="bg-white p-8 rounded-2xl shadow-sm border-2 border-blue-500">
        <h3 class="text-xl font-bold mb-2">Contemporary</h3>
        <p class="text-gray-500 mb-4">Sundays 10:30 AM</p>
        <p class="text-gray-600">Modern worship with band</p>
      </div>
      <div class="bg-white p-8 rounded-2xl shadow-sm">
        <h3 class="text-xl font-bold mb-2">Evening</h3>
        <p class="text-gray-500 mb-4">Sundays 6:00 PM</p>
        <p class="text-gray-600">Intimate acoustic worship</p>
      </div>
    </div>
  </div>
</section>
<section id="contact" class="py-20 max-w-6xl mx-auto px-4">
  <div class="grid md:grid-cols-2 gap-12">
    <div>
      <h2 class="text-4xl font-bold mb-6">Get In Touch</h2>
      <p class="text-gray-600 mb-6">We'd love to hear from you</p>
      <div class="space-y-4">
        <p><strong>Address:</strong> 123 Faith Avenue</p>
        <p><strong>Email:</strong> hello@{slugify(church_name)}.org</p>
        <p><strong>Phone:</strong> (555) 123-4567</p>
      </div>
    </div>
    <div class="bg-gray-50 p-8 rounded-2xl">
      <form class="space-y-4">
        <input type="text" placeholder="Name" class="w-full p-3 rounded-lg border">
        <input type="email" placeholder="Email" class="w-full p-3 rounded-lg border">
        <textarea placeholder="Message" rows="4" class="w-full p-3 rounded-lg border"></textarea>
        <button class="w-full bg-gray-900 text-white py-3 rounded-lg font-semibold">Send Message</button>
      </form>
    </div>
  </div>
</section>
<footer class="bg-gray-900 text-white py-12">
  <div class="max-w-6xl mx-auto px-4 text-center">
    <p class="text-2xl font-bold mb-4">{church_name}</p>
    <p class="text-gray-400">© {datetime.now().year} All rights reserved</p>
  </div>
</footer>
</body></html>'''

def generate_traditional(church_name):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{church_name} - Home</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
<style>body{{font-family:'Lato',sans-serif}} h1,h2,h3{{font-family:'Crimson Text',serif}}</style>
</head><body class="bg-amber-50 text-gray-800">
<nav class="bg-white shadow-md">
  <div class="max-w-6xl mx-auto px-4 py-4 flex justify-between items-center">
    <span class="text-2xl font-bold text-amber-900" style="font-family:'Crimson Text',serif">{church_name}</span>
    <div class="hidden md:flex space-x-6">
      <a href="#" class="text-amber-800 hover:text-amber-900">Home</a>
      <a href="#about" class="text-amber-800 hover:text-amber-900">About</a>
      <a href="#services" class="text-amber-800 hover:text-amber-900">Services</a>
      <a href="#contact" class="text-amber-800 hover:text-amber-900">Contact</a>
    </div>
  </div>
</nav>
<header class="bg-amber-100 py-20 text-center">
  <div class="max-w-4xl mx-auto px-4">
    <h1 class="text-5xl md:text-6xl font-bold text-amber-900 mb-4">{church_name}</h1>
    <p class="text-xl text-amber-800 italic">"A beacon of faith in our community"</p>
    <div class="mt-8">
      <a href="#services" class="bg-amber-800 text-white px-8 py-3 rounded font-semibold hover:bg-amber-900">Service Times</a>
    </div>
  </div>
</header>
<section id="about" class="py-16 max-w-4xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-bold text-amber-900 mb-6">Welcome to Our Church Family</h2>
  <p class="text-lg leading-relaxed mb-6">For generations, {church_name} has served as a spiritual home for families in our community. We invite you to join us in worship, fellowship, and service.</p>
  <div class="grid md:grid-cols-3 gap-6 mt-8">
    <div class="p-6 bg-white rounded-lg shadow">
      <p class="text-3xl font-bold text-amber-800">50+</p>
      <p class="text-amber-700">Years of Faith</p>
    </div>
    <div class="p-6 bg-white rounded-lg shadow">
      <p class="text-3xl font-bold text-amber-800">500+</p>
      <p class="text-amber-700">Church Family</p>
    </div>
    <div class="p-6 bg-white rounded-lg shadow">
      <p class="text-3xl font-bold text-amber-800">20+</p>
      <p class="text-amber-700">Ministries</p>
    </div>
  </div>
</section>
<section id="services" class="py-16 bg-white">
  <div class="max-w-4xl mx-auto px-4 text-center">
    <h2 class="text-3xl font-bold text-amber-900 mb-8">Worship Services</h2>
    <div class="space-y-4">
      <div class="border-l-4 border-amber-800 pl-6 py-4 bg-amber-50">
        <h3 class="text-xl font-bold text-amber-900">Sunday Worship</h3>
        <p class="text-amber-700">8:00 AM & 10:30 AM</p>
        <p class="text-gray-600 mt-2">Traditional service with hymns and organ</p>
      </div>
      <div class="border-l-4 border-amber-600 pl-6 py-4 bg-amber-50">
        <h3 class="text-xl font-bold text-amber-900">Sunday School</h3>
        <p class="text-amber-700">9:15 AM</p>
        <p class="text-gray-600 mt-2">Classes for all ages</p>
      </div>
      <div class="border-l-4 border-amber-400 pl-6 py-4 bg-amber-50">
        <h3 class="text-xl font-bold text-amber-900">Evening Prayer</h3>
        <p class="text-amber-700">Wednesday 7:00 PM</p>
        <p class="text-gray-600 mt-2">Midweek worship and prayer</p>
      </div>
    </div>
  </div>
</section>
<section id="contact" class="py-16 bg-amber-100">
  <div class="max-w-4xl mx-auto px-4 text-center">
    <h2 class="text-3xl font-bold text-amber-900 mb-6">Contact Us</h2>
    <div class="grid md:grid-cols-2 gap-8 text-left">
      <div>
        <h3 class="font-bold text-amber-800 mb-2">Address</h3>
        <p>123 Faith Avenue<br>Anytown, ST 12345</p>
        <h3 class="font-bold text-amber-800 mb-2 mt-4">Phone</h3>
        <p>(555) 123-4567</p>
        <h3 class="font-bold text-amber-800 mb-2 mt-4">Email</h3>
        <p>office@{slugify(church_name)}.org</p>
      </div>
      <div class="bg-white p-6 rounded-lg shadow">
        <h3 class="font-bold text-amber-800 mb-4">Send a Message</h3>
        <input type="text" placeholder="Your Name" class="w-full p-3 mb-3 border rounded">
        <input type="email" placeholder="Your Email" class="w-full p-3 mb-3 border rounded">
        <textarea placeholder="Your Message" rows="3" class="w-full p-3 mb-3 border rounded"></textarea>
        <button class="w-full bg-amber-800 text-white py-3 rounded font-semibold hover:bg-amber-900">Send</button>
      </div>
    </div>
  </div>
</section>
<footer class="bg-amber-900 text-amber-100 py-8 text-center">
  <p class="text-lg font-semibold">{church_name}</p>
  <p class="mt-2">© {datetime.now().year}</p>
</footer>
</body></html>'''

def generate_contemporary(church_name):
    return f'''<!DOCTYPE html>
<html lang="en" class="dark"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{church_name}</title>
<script src="https://cdn.tailwindcss.com"></script>
<script>tailwind.config={{darkMode:'class',theme:{{extend:{{colors:{{accent:'#8b5cf6'}}}}}}}}</script>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>body{{font-family:'Outfit',sans-serif}}</style>
</head><body class="bg-gray-950 text-white">
<nav class="fixed w-full bg-gray-950/90 backdrop-blur border-b border-gray-800 z-50">
  <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
    <span class="text-2xl font-bold bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">{church_name}</span>
    <div class="hidden md:flex space-x-6">
      <a href="#about" class="text-gray-400 hover:text-white transition">About</a>
      <a href="#experience" class="text-gray-400 hover:text-white transition">Experience</a>
      <a href="#connect" class="text-gray-400 hover:text-white transition">Connect</a>
    </div>
    <a href="#experience" class="bg-gradient-to-r from-violet-600 to-fuchsia-600 px-6 py-2 rounded-full font-semibold hover:opacity-90 transition">Join Us</a>
  </div>
</nav>
<section class="min-h-screen flex items-center justify-center relative overflow-hidden pt-20">
  <div class="absolute inset-0 bg-gradient-to-br from-violet-900/20 via-gray-950 to-fuchsia-900/20"></div>
  <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-violet-600/20 rounded-full blur-3xl"></div>
  <div class="relative z-10 text-center px-4 max-w-4xl mx-auto">
    <p class="text-violet-400 font-semibold mb-4 tracking-wide uppercase">Welcome Home</p>
    <h1 class="text-6xl md:text-8xl font-bold mb-6 leading-tight">{church_name}</h1>
    <p class="text-xl md:text-2xl text-gray-400 mb-10 max-w-2xl mx-auto">Experience authentic community, powerful worship, and a place to belong</p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      <a href="#experience" class="bg-white text-gray-950 px-8 py-4 rounded-full font-bold text-lg hover:bg-gray-200 transition">Plan Your Visit</a>
      <a href="#about" class="border border-gray-700 text-white px-8 py-4 rounded-full font-bold text-lg hover:bg-gray-800 transition">Learn More</a>
    </div>
  </div>
</section>
<section id="about" class="py-24 bg-gray-900">
  <div class="max-w-6xl mx-auto px-4">
    <div class="grid md:grid-cols-2 gap-16 items-center">
      <div>
        <p class="text-violet-400 font-semibold mb-2">WHO WE ARE</p>
        <h2 class="text-4xl md:text-5xl font-bold mb-6">A Church For The <span class="bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">Modern World</span></h2>
        <p class="text-gray-400 text-lg mb-6">{church_name} isn't your grandmother's church. We're a community of real people, asking real questions, and discovering real faith together.</p>
        <div class="grid grid-cols-3 gap-6 mt-8">
          <div class="text-center">
            <p class="text-4xl font-bold text-violet-400">50+</p>
            <p class="text-gray-500 text-sm">Years</p>
          </div>
          <div class="text-center">
            <p class="text-4xl font-bold text-violet-400">500+</p>
            <p class="text-gray-500 text-sm">People</p>
          </div>
          <div class="text-center">
            <p class="text-4xl font-bold text-violet-400">1</p>
            <p class="text-gray-500 text-sm">Mission</p>
          </div>
        </div>
      </div>
      <div class="relative">
        <div class="absolute -inset-4 bg-gradient-to-r from-violet-600 to-fuchsia-600 rounded-2xl blur-lg opacity-30"></div>
        <div class="relative bg-gray-800 rounded-2xl h-96 flex items-center justify-center text-gray-600">
          [Church Community Photo]
        </div>
      </div>
    </div>
  </div>
</section>
<section id="experience" class="py-24 bg-gray-950">
  <div class="max-w-6xl mx-auto px-4">
    <div class="text-center mb-16">
      <p class="text-violet-400 font-semibold mb-2">WORSHIP</p>
      <h2 class="text-4xl md:text-5xl font-bold mb-4">The Experience</h2>
      <p class="text-gray-400 max-w-2xl mx-auto">Sunday mornings designed for connection - with God and each other</p>
    </div>
    <div class="grid md:grid-cols-3 gap-6">
      <div class="group relative bg-gray-900 p-8 rounded-2xl border border-gray-800 hover:border-violet-500/50 transition">
        <div class="w-12 h-12 bg-violet-500/20 rounded-xl flex items-center justify-center mb-4">
          <span class="text-2xl">🎵</span>
        </div>
        <h3 class="text-xl font-bold mb-2">Modern Worship</h3>
        <p class="text-gray-500 mb-4">Sundays 9:30 AM</p>
        <p class="text-gray-400">Contemporary music with live band</p>
      </div>
      <div class="group relative bg-gradient-to-br from-violet-900/20 to-fuchsia-900/20 p-8 rounded-2xl border border-violet-500/50">
        <div class="w-12 h-12 bg-violet-500 rounded-xl flex items-center justify-center mb-4">
          <span class="text-2xl">☕</span>
        </div>
        <h3 class="text-xl font-bold mb-2">Coffee & Connect</h3>
        <p class="text-gray-500 mb-4">Sundays 11:00 AM</p>
        <p class="text-gray-400">Build relationships after service</p>
      </div>
      <div class="group relative bg-gray-900 p-8 rounded-2xl border border-gray-800 hover:border-violet-500/50 transition">
        <div class="w-12 h-12 bg-violet-500/20 rounded-xl flex items-center justify-center mb-4">
          <span class="text-2xl">💬</span>
        </div>
        <h3 class="text-xl font-bold mb-2">Real Talk</h3>
        <p class="text-gray-500 mb-4">Sundays 11:30 AM</p>
        <p class="text-gray-400">Discussion groups for deeper dive</p>
      </div>
    </div>
  </div>
</section>
<section id="connect" class="py-24 bg-gray-900">
  <div class="max-w-4xl mx-auto px-4 text-center">
    <h2 class="text-4xl md:text-5xl font-bold mb-6">Ready to <span class="bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">Connect</span>?</h2>
    <p class="text-gray-400 text-lg mb-8">Take the first step. We'd love to meet you.</p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      <a href="#" class="bg-gradient-to-r from-violet-600 to-fuchsia-600 px-8 py-4 rounded-full font-bold text-lg hover:opacity-90 transition">Plan Your Visit</a>
      <a href="#" class="border border-gray-700 text-white px-8 py-4 rounded-full font-bold text-lg hover:bg-gray-800 transition">Contact Us</a>
    </div>
  </div>
</section>
<footer class="bg-gray-950 border-t border-gray-900 py-12">
  <div class="max-w-6xl mx-auto px-4 text-center">
    <p class="text-2xl font-bold bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent mb-4">{church_name}</p>
    <p class="text-gray-600">© {datetime.now().year} • Making faith accessible</p>
  </div>
</footer>
</body></html>'''

def main():
    args = sys.argv[1:]
    
    if '--output' in args:
        idx = args.index('--output')
        output_file = args[idx + 1]
        args = args[:idx] + args[idx+2:]
    else:
        output_file = None
    
    if len(args) < 1:
        print("Usage: python3 church-mockup-generator.py 'Church Name' [modern|traditional|contemporary] [--output path]")
        print("Example: python3 church-mockup-generator.py 'Tri-Cities UMC' modern")
        sys.exit(1)
    
    church_name = args[0]
    style = args[1].lower() if len(args) > 1 else 'modern'
    
    if style == 'modern':
        html = generate_modern(church_name)
    elif style == 'traditional':
        html = generate_traditional(church_name)
    elif style == 'contemporary':
        html = generate_contemporary(church_name)
    else:
        print(f"Unknown style: {style}. Use: modern, traditional, or contemporary")
        sys.exit(1)
    
    if not output_file:
        output_file = f"{slugify(church_name)}-{style}.html"
    
    with open(output_file, 'w') as f:
        f.write(html)
    
    print(f"✅ Generated: {output_file}")
    print(f"   Style: {style.title()}")
    print(f"   Church: {church_name}")
    print(f"\nOpen {output_file} in your browser to view")

if __name__ == '__main__':
    main()
