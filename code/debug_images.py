import cv2
from pathlib import Path

images = [
    "dataset/images/test/case_001/img_1.jpg",
    "dataset/images/test/case_001/img_2.jpg",
    "dataset/images/test/case_001/img_3.jpg",
]

for image_path in images:
    print("\n", image_path)

    image = cv2.imread(image_path)

    print("cv2 result:", image is not None)

    if image is not None:
        print("shape:", image.shape)