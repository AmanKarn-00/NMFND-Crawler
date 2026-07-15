import os
import requests
from pathlib import Path


class ImageDownloader:

    def __init__(self, save_dir="data/images/real"):

        self.save_dir = Path(save_dir)

        self.save_dir.mkdir(parents=True, exist_ok=True)

    def download(self, image_url, image_name):

        if not image_url:
            return None

        filename = f"{image_name:06}.jpg"

        filepath = self.save_dir / filename

        # Skip if already exists
        if filepath.exists():
            return str(filepath)

        try:

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            r = requests.get(image_url, headers=headers, timeout=20)

            r.raise_for_status()

            with open(filepath, "wb") as f:
                f.write(r.content)

            return str(filepath)

        except Exception as e:

            print(e)

            return None