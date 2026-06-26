# code/debug_pillow.py

from PIL import Image

images = [
    "dataset/images/test/case_001/img_1.jpg",
    "dataset/images/test/case_001/img_2.jpg",
    "dataset/images/test/case_001/img_3.jpg",
]

for image_path in images:
    print("\n", image_path)

    try:
        img = Image.open(image_path)
        print("PIL OK")
        print("format:", img.format)
        print("size:", img.size)
        print("mode:", img.mode)
    except Exception as e:
        print("PIL ERROR:", e)