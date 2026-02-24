import concurrent.futures
import requests
import time 
import os

os.makedirs("images", exist_ok=True)

def download_image(image_id):
  url = f"https://picsum.photos/id/{image_id}/400/400"
  response = requests.get(url)
  if response.status_code == 200:
    with open(f"images/img_{image_id}.jpg", "wb") as f:
      f.write(response.content)
    print(f"Thread: Already load {image_id} image")
