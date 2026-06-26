import cv2
from PIL import Image
import numpy as np

def analyze_image_quality(image_path):
    try:
        pil_image = Image.open(image_path).convert("RGB")

        image = cv2.cvtColor(
            np.array(pil_image),
            cv2.COLOR_RGB2BGR
        )

    except Exception:
        return {
            "valid": False,
            "issues": ["image_not_readable"]
        }

    height, width = image.shape[:2]

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur_score = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    brightness = gray.mean()

    issues = []

    if width < 300 or height < 300:
        issues.append("low_resolution")

    if blur_score < 100:
        issues.append("blurry")

    if brightness < 40:
        issues.append("too_dark")

    if brightness > 220:
        issues.append("overexposed")

    return {
    "valid": len(issues) == 0,
    "issues": issues,
    "width": int(width),
    "height": int(height),
    "blur_score": float(round(blur_score, 2)),
    "brightness": float(round(brightness, 2))
}