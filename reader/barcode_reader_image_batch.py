import os
import cv2
from pyzbar.pyzbar import decode

def read_barcode_from_input():
    """
    Reads barcode images from the 'input/' folder and prints decoded data.
    """
    input_dir = "input"
    if not os.path.exists(input_dir):
        print("[✘] 'input/' folder not found.")
        return

    images = [f for f in os.listdir(input_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if not images:
        print("[✘] No image files found in 'input/' folder.")
        return

    for image_file in images:
        image_path = os.path.join(input_dir, image_file)
        image = cv2.imread(image_path)

        if image is None:
            print(f"[✘] Failed to read image: {image_path}")
            continue

        decoded_objects = decode(image)
        if not decoded_objects:
            print(f"[!] No barcode detected in '{image_file}'.")
        else:
            print(f"[✔] Decoded barcodes in '{image_file}':")
            for obj in decoded_objects:
                print(f"    → {obj.data.decode('utf-8')} (Type: {obj.type})")

if __name__ == "__main__":
    read_barcode_from_input()
