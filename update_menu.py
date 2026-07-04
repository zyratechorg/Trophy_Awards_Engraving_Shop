import glob
import re

html_files = glob.glob('*.html')

pattern_desktop = r'<li>\s*<a href="index\.html" class="nav-link(?: active)?" id="nav-home">Home</a>\s*</li>\s*<li>\s*<a href="home2\.html" class="nav-link(?: active)?" id="nav-home2">Home 2</a>\s*</li>'
replacement_desktop = """<li class="nav-dropdown">
          <a href="#" class="nav-link" id="nav-home-dropdown" onclick="event.preventDefault();">Home <i class="ph ph-caret-down"></i></a>
          <ul class="dropdown-menu">
            <li><a href="index.html" class="dropdown-link" id="nav-home">Home 1</a></li>
            <li><a href="home2.html" class="dropdown-link" id="nav-home2">Home 2</a></li>
          </ul>
        </li>"""

pattern_mobile = r'<a href="index\.html" class="mobile-nav-link(?: active)?"><span class="link-icon"><i class="ph ph-house"></i></span>Home</a>\s*<a href="home2\.html" class="mobile-nav-link(?: active)?"><span class="link-icon"><i class="ph ph-star"></i></span>Home 2</a>'
replacement_mobile = """<div class="mobile-nav-dropdown">
      <div class="mobile-nav-link" style="cursor:pointer;" onclick="var el = this.nextElementSibling; el.style.display = el.style.display === 'none' ? 'flex' : 'none';">
        <span class="link-icon"><i class="ph ph-house"></i></span>Home <i class="ph ph-caret-down" style="margin-left:auto;"></i>
      </div>
      <div class="mobile-dropdown-content" style="display: none; flex-direction: column; padding-left: 2rem;">
        <a href="index.html" class="mobile-nav-link" style="padding: 0.5rem 1rem;">Home 1</a>
        <a href="home2.html" class="mobile-nav-link" style="padding: 0.5rem 1rem;">Home 2</a>
      </div>
    </div>"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = re.sub(pattern_desktop, replacement_desktop, content)
    new_content = re.sub(pattern_mobile, replacement_mobile, new_content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"No match found in {file}")
