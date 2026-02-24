import concurrent.futures
import time
import os
from PIL import Image, ImageFilter

os.makedirs("output", exist_ok=True)

def process_image(filename):
    if not filename.endswith(".jpg"):
        return
    
    filepath = os.path.join("images", filename)
    try:
        img = Image.open(filepath)
        img = img.convert("L") 
        img = img.filter(ImageFilter.GaussianBlur(radius=2))
        img.thumbnail((150, 150))
        
        output_path = os.path.join("output", f"processed_{filename}")
        img.save(output_path)
        print(f"Process: Already process {filename} (working on Process ID: {os.getpid()})")
    except Exception as e:
        print(f"Error processing {filename}: {e}")

if __name__ == "__main__":
    image_files = os.listdir("images")
    
    print("Start Process Pool (CPU Bound)...")
    start = time.time()
    
    with concurrent.futures.ProcessPoolExecutor() as executor:
        executor.map(process_image, image_files)
        
    print(f"\nTime to use: {time.time() - start:.2f} s")
