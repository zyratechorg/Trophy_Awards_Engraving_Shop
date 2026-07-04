import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

pattern = re.compile(r'(<img src="images/logo-light\.png"[^>]*>)\s*</a>', re.DOTALL)

brand_text = r'''\1
        <span class="nav-logo-text">
          <span class="brand-name">Trophy & Awards</span>
          <span class="brand-sub">Engraving Shop</span>
        </span>
      </a>'''

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = pattern.sub(brand_text, content)
    
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated {f}")
