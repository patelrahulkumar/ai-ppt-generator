import requests
import os
from dotenv import load_dotenv

load_dotenv()

UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY")

def fetch_image(keyword, index):
    url = f"https://api.unsplash.com/photos/random?query={keyword}&client_id={UNSPLASH_ACCESS_KEY}"

    try:
        response = requests.get(url).json()

        if "urls" not in response:
            return None

        image_url = response['urls']['regular']
        img_data = requests.get(image_url).content

        os.makedirs("temp", exist_ok=True)
        path = f"temp/img_{index}.jpg"

        with open(path, 'wb') as f:
            f.write(img_data)

        return path

    except Exception as e:
        print("Image Error:", e)
        return None