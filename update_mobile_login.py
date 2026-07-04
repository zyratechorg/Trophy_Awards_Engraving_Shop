import glob
import re

html_files = glob.glob('*.html')

pattern = r'<div class="mobile-menu-footer">\s*<a href="order\.html" class="btn btn-primary">\s*<i class="ph ph-pen-nib"></i> Order Now\s*</a>\s*<a href="contact\.html#quote" class="mobile-quote-btn">Request a Free Quote →</a>\s*</div>'

replacement = """<div class="mobile-menu-footer">
    <a href="login.html" class="btn btn-outline" style="width:100%; justify-content:center; margin-bottom:0.5rem;">
      <i class="ph ph-user"></i> Login
    </a>
    <a href="order.html" class="btn btn-primary" style="width:100%; justify-content:center;">
      <i class="ph ph-pen-nib"></i> Order Now
    </a>
    <a href="contact.html#quote" class="mobile-quote-btn">Request a Free Quote →</a>
  </div>"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = re.sub(pattern, replacement, content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"No match found in {file}")
