from pathlib import Path
from image_quality import analyze_image_quality

image_path = Path(
    "dataset/images/sample/case_001/img_1.jpg"
)

result = analyze_image_quality(image_path)

print(result)