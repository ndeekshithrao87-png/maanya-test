import os, re
import random

# Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Update Our Story section
html = html.replace('content: "Photo of vadhina / atelier here";', '')
html = html.replace('background: linear-gradient(150deg, #8C3A4E, #12312D);', 'background: url(\'https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=800&q=80\') center/cover;')

# Replace the specific coll-card divs that are NOT links with anchor tags
# We will just rewrite the coll-grid for safety
coll_grid_start = html.find('<div class="coll-grid reveal">')
coll_grid_end = html.find('<!--', coll_grid_start)
if coll_grid_end == -1:
    coll_grid_end = html.find('</section>', coll_grid_start)

# In index.html, there are 4 cards, first is Sarees, second Kurtis, etc. Let's just do a regex replace on the specific divs.
html = re.sub(r'<div class="coll-card">\s*<div class="swatch c2"></div>\s*<div class="label"><span class="name">Kurtis</span>[^<]*<span class="count">[^<]*</span></div>\s*</div>', r'<a href="kurtis.html" class="coll-card">\n          <div class="swatch c2"></div>\n          <div class="label"><span class="name">Kurtis</span><span class="count">Daily & Festive</span></div>\n        </a>', html)
html = re.sub(r'<div class="coll-card">\s*<div class="swatch c3"></div>\s*<div class="label"><span class="name">.*?</span>[^<]*<span class="count">[^<]*</span></div>\s*</div>', r'<a href="lehengas.html" class="coll-card">\n          <div class="swatch c3"></div>\n          <div class="label"><span class="name">Lehengas</span><span class="count">Bridal & Party</span></div>\n        </a>', html)
html = re.sub(r'<div class="coll-card">\s*<div class="swatch c4"></div>\s*<div class="label"><span class="name">.*?</span>[^<]*<span class="count">[^<]*</span></div>\s*</div>', r'<a href="salwars.html" class="coll-card">\n          <div class="swatch c4"></div>\n          <div class="label"><span class="name">Salwar Suits</span><span class="count">Elegant Sets</span></div>\n        </a>', html)


with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

categories = [
    ('sarees.html', 'Sarees', 'saree', ['Maroon Zari Saree', 'Emerald Silk Saree', 'Gold Chiffon Saree', 'Rose Cotton Saree', 'Wine Banarasi Saree', 'Teal Organza Saree']),
    ('kurtis.html', 'Kurtis', 'kurti', ['Yellow Cotton Kurti', 'Blue Anarkali Kurti', 'White Chikankari Kurti', 'Pink Floral Kurti', 'Black Georgette Kurti', 'Green Rayon Kurti']),
    ('lehengas.html', 'Lehengas', 'lehenga', ['Red Bridal Lehenga', 'Pastel Net Lehenga', 'Yellow Haldi Lehenga', 'Blue Velvet Lehenga', 'Pink Floral Lehenga', 'Green Silk Lehenga']),
    ('salwars.html', 'Salwar Suits', 'salwar', ['Punjabi Patiala Suit', 'Sharara Suit', 'Palazzo Suit', 'Churidar Suit', 'Anarkali Suit', 'Straight Cut Suit'])
]

with open('sarees.html', 'r', encoding='utf-8') as f:
    template = f.read()

for filename, title, keyword, items in categories:
    content = template
    content = re.sub(r'<title>.*?</title>', f'<title>{title} — Maanya Boutique</title>', content)
    content = re.sub(r'<h1>.*?Collection</h1>', f'<h1>{title} Collection</h1>', content)
    content = re.sub(r'<span>Ethnic Wear</span>', f'<span>{title}</span>', content)
    
    grid_start = content.find('<div class="prod-grid">') + len('<div class="prod-grid">')
    grid_end = content.find('</div>\n\n</body>')
    
    new_grid = '\n'
    for i, item in enumerate(items):
        price = f'₹{random.randint(2, 9)},{random.randint(10,99)}0'
        # Using placeholder image service with keywords
        img_url = f'https://loremflickr.com/400/500/traditional,clothing,india,{keyword}/all?lock={i+1}'
        wa_text = f"Hi! I'm interested in the {item}"
        new_grid += f'''
  <div class="prod-card">
    <div class="prod-img"><img src="{img_url}" alt="{item}"></div>
    <div class="prod-info">
      <span class="name">{item}</span>
      <span class="price">{price}</span>
      <a href="https://wa.me/919177961074?text={wa_text.replace(" ", "%20")}" class="enquire">Enquire on WhatsApp</a>
    </div>
  </div>
'''
    content = content[:grid_start] + new_grid + content[grid_end:]
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print('Done')
