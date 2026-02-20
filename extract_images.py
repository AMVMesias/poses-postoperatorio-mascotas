import json
import base64
import os

NOTEBOOK_PATH = "pet_pose_filtered.ipynb"
ASSETS_DIR = "assets"

def extract_images():
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

    with open(NOTEBOOK_PATH, 'r', encoding='utf-8') as f:
        notebook = json.load(f)

    image_count = 1
    for cell in notebook.get('cells', []):
        if cell.get('cell_type') == 'code':
            for output in cell.get('outputs', []):
                if output.get('output_type') == 'display_data':
                    data = output.get('data', {})
                    if 'image/png' in data:
                        image_data = data['image/png']
                        # Sometimes it's a list of strings, sometimes a single string
                        if isinstance(image_data, list):
                            image_data = "".join(image_data)
                        
                        try:
                            decoded = base64.b64decode(image_data)
                            img_path = os.path.join(ASSETS_DIR, f"output_image_{image_count}.png")
                            with open(img_path, "wb") as img_file:
                                img_file.write(decoded)
                            print(f"Extracted: {img_path}")
                            image_count += 1
                        except Exception as e:
                            print(f"Error decoding image {image_count}: {e}")

if __name__ == "__main__":
    extract_images()
