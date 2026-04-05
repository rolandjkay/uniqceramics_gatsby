import os
import json

SUPPORTED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}

def generate_json(directory):
    products = []

    for product_id in sorted(os.listdir(directory)):
        product_path = os.path.join(directory, product_id)

        if not os.path.isdir(product_path):
            continue

        image_files = sorted([
            f for f in os.listdir(product_path)
            if os.path.splitext(f)[1].lower() in SUPPORTED_EXTENSIONS
        ])

        gallery = [
            {
                "image": f"/products/{product_id}/{image_file}",
                "alt": "Image coming soon" if product_id == "default" else "Product Image"
            }
            for image_file in image_files
        ]

        products.append({"productId": product_id, "gallery": gallery})

    return products


# Paths are relative to this script's location so it works from any working directory
script_dir = os.path.dirname(os.path.abspath(__file__))
directory = os.path.join(script_dir, '../../static/products')
output_file = os.path.join(script_dir, 'product_images.json')

product_data = generate_json(directory)

with open(output_file, "w") as json_file:
    json.dump(product_data, json_file, indent=2)

print("product_images.json created successfully.")
