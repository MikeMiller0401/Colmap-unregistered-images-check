import os

# Modify your path
images_txt_path = "...yourpath/sparse/0/images.txt"   # your images.txt, need export from COLMAP
images_folder = "...yourpath/images"                  # your input images disk

registered_images = set()
with open(images_txt_path, "r") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) <= 10:
            image_name = parts[-1]
            registered_images.add(image_name)

all_images = {f for f in os.listdir(images_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))}

failed_images = sorted(all_images - registered_images)

print("registered_images:", len(registered_images))
print("all_images:", len(all_images))
print("failed_images:", len(failed_images))
print("failed_images:")
for img in failed_images:
    print("  ", img)
