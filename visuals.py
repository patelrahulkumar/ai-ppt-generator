from PIL import Image, ImageDraw
import os
import random
import matplotlib.pyplot as plt


#  BACKGROUND GENERATOR
from PIL import Image, ImageDraw
import os

def generate_background(index):
    img = Image.new("RGB", (1280, 720), color=(20, 40, 80))  # DARK BLUE

    draw = ImageDraw.Draw(img)

    # gradient-style strip
    draw.rectangle([0, 0, 1280, 250], fill=(40, 90, 160))

    os.makedirs("temp", exist_ok=True)
    path = f"temp/bg_{index}.png"

    img.save(path)

    return path


#  CHART GENERATOR
def generate_chart(points, index):
    values = []
    labels = []

    for i, p in enumerate(points):
        numbers = ''.join(filter(str.isdigit, p))
        if numbers:
            labels.append(f"Item {i+1}")
            values.append(int(numbers))

    if not values:
        return None

    plt.figure()
    plt.bar(labels, values)

    path = f"temp/chart_{index}.png"
    plt.savefig(path)
    plt.close()

    return path