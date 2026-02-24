import asyncio
import aiohttp
import time
import os

os.makedirs("images", exist_ok=True)

async def download_image(session, image_id):
  url = f"https://picsum.photos/id/{image_id}.jpg/400/400"
  async with session.get(url) as response:
    if response.status == 200:
      content = await response.read()
      with open(f"images/,images/img_{image_id}.jpg", "wb") as f:
        f.write(content)
      print(f"Async: Already load {image_id} image")

async def main(image_ids):
    async with aiohttp.ClientSession() as session:
        tasks = [download_image(session, img_id) for img_id in image_ids]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    image_ids = list(range(40, 70)) 

    print("Start download with Asyncio...")
    start = time.time()
    
    asyncio.run(main(image_ids))
        
    print(f"\nTime to use is: {time.time() - start:.2f} s")
