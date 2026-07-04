from PIL import Image

# Load the uploaded image
img_path = r"C:\Users\Dell\.gemini\antigravity-ide\brain\e6c41dd8-6834-4fc8-962e-36cfc3deb5fc\media__1783153690589.jpg"
img = Image.open(img_path).convert("RGBA")

width, height = img.size

# Split image into top and bottom
top_half = img.crop((0, 0, width, height // 2))
bottom_half = img.crop((0, height // 2, width, height))

def make_transparent(image, bg_color="white", tolerance=30):
    datas = image.getdata()
    new_data = []
    
    for item in datas:
        r, g, b, a = item
        if bg_color == "white":
            if r > 255 - tolerance and g > 255 - tolerance and b > 255 - tolerance:
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
        elif bg_color == "black":
            if r < tolerance and g < tolerance and b < tolerance:
                new_data.append((0, 0, 0, 0))
            else:
                new_data.append(item)
    
    image.putdata(new_data)
    return image

# Make backgrounds transparent
logo_light = make_transparent(top_half, "white", 40)
logo_dark = make_transparent(bottom_half, "black", 40)

# Save the logos
out_light = r"d:\projects\trophy & Awards Engraving Shop Website\images\logo-light.png"
out_dark = r"d:\projects\trophy & Awards Engraving Shop Website\images\logo-dark.png"

logo_light.save(out_light, "PNG")
logo_dark.save(out_dark, "PNG")

print("Logos successfully split and saved to images folder.")
