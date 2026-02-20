import os
import json

NOTEBOOK_PATH = "c:/Users/mesia/Desktop/Universidad/Moviles/3P/Gatos y Perros Med/pet_pose_filtered.ipynb"
OUTPUT_MD = "c:/Users/mesia/Desktop/Universidad/Moviles/3P/Gatos y Perros Med/image_map.md"

def map_images():
    with open(NOTEBOOK_PATH, 'r', encoding='utf-8') as f:
        notebook = json.load(f)

    image_count = 1
    with open(OUTPUT_MD, 'w', encoding='utf-8') as md_file:
        for cell in notebook.get('cells', []):
            if cell.get('cell_type') == 'code':
                source = "".join(cell.get('source', []))
                for output in cell.get('outputs', []):
                    if output.get('output_type') == 'display_data':
                        data = output.get('data', {})
                        if 'image/png' in data:
                            md_file.write(f"### output_image_{image_count}.png\n")
                            md_file.write("```python\n")
                            md_file.write(source[:500] + "\n...\n") # Context
                            md_file.write("```\n\n")
                            image_count += 1
if __name__ == "__main__":
    map_images()
