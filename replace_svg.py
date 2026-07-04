import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
pattern = re.compile(r'<span class="nav-logo-icon">.*?</span>', re.DOTALL)

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = pattern.sub(r'<span class="nav-logo-icon"><div class="site-logo"></div></span>', content)
    
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated {f}")
