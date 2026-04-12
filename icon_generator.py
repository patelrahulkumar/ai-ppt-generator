import os
from PIL import Image, ImageDraw

def generate_icon(index):
    os.makedirs("temp", exist_ok=True)

    img = Image.new("RGB", (100, 100), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.ellipse([20, 20, 80, 80], fill=(50, 100, 200))

    path = f"temp/icon_{index}.png"
    img.save(path)

    return path