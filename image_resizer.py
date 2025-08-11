import os
from PIL import Image

# --- Configuration ---
input_folder = "images"        # Folder with original images
output_folder = "resized"      # Folder for resized images
resize_width = 800             # Target width
resize_height = 800            # Target height
keep_aspect_ratio = False      # Force exact size
output_format = "PNG"          # Always output as PNG
# ----------------------

allowed_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp"}

if not os.path.exists(input_folder):
    print(f"\n❌ Input folder does not exist: {input_folder}")
    print("Create the folder and add some images (allowed extensions:", ", ".join(allowed_extensions), ").")
    exit()

os.makedirs(output_folder, exist_ok=True)

images = [f for f in os.listdir(input_folder) if os.path.splitext(f)[1].lower() in allowed_extensions]

if not images:
    print(f"\n❌ No images found in folder: {input_folder}")
    exit()

print(f"\nFound {len(images)} image(s). Processing to folder: {output_folder}")

processed = 0
failed = 0

for img_name in images:
    try:
        img_path = os.path.join(input_folder, img_name)
        img = Image.open(img_path)

        if keep_aspect_ratio:
            img.thumbnail((resize_width, resize_height))
        else:
            img = img.resize((resize_width, resize_height))

        new_name = os.path.splitext(img_name)[0] + ".png"
        save_path = os.path.join(output_folder, new_name)

        img.save(save_path, output_format)

        print(f"✅ {img_name} -> {new_name} | Size: {img.width}×{img.height} px")
        processed += 1

    except Exception as e:
        print(f"❌ Failed to process {img_name}: {e}")
        failed += 1

print("-----")
print(f"Done. Processed: {processed}, Failed: {failed}")
