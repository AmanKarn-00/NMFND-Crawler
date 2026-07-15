import requests

import os

def download_image(url, save_path):

    if not url:

        return False

    r = requests.get(url, timeout=20)

    if r.status_code == 200:

        with open(save_path,"wb") as f:

            f.write(r.content)

        return True

    return False