from PIL import Image
import os

original_image = Image.open('1.jpg')

width, height = original_image.size
new_width = width // 3
new_height = height // 3

resized_image = original_image.resize((new_width, new_height))
resized_image.save('resized_image.jpg')

horizontal_mirror = original_image.transpose(Image.FLIP_LEFT_RIGHT)
horizontal_mirror.save('horizontal_mirror.jpg')


vertical_mirror = original_image.transpose(Image.FLIP_TOP_BOTTOM)
vertical_mirror.save('vertical_mirror.jpg')