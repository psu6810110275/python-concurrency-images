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

if __name__ == "__main__":
  image_ids = list(range(10,40))

  print("Start download with Threading...")
  start = time.time()

  with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(download_image, image_ids)

  print(f"\nTime to use is: {time.time() - start:.2f} s")
