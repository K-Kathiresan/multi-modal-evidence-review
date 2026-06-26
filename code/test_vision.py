from vision_agent import analyze_images

result = analyze_images([
    "dataset/images/sample/case_001/img_1.jpg"
])

print(type(result))
print(result)