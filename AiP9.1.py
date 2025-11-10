from PIL import Image
import os

img = Image.open('1.jpg')

img.show()

width, height = img.size
print(f"Размер изображения: {width} x {height} пикселей")
print(f"Формат файла: {img.format}")
print(f"Цветовая модель: {img.mode}")