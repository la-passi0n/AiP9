from PIL import Image, ImageDraw, ImageFont
import os

output_folder = 'watermarked_image'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)


watermark_text = "Baranov A"

image1 = Image.open('1.jpg')

draw1 = ImageDraw.Draw(image1)
font1 = ImageFont.load_default()

text_bbox = draw1.textbbox((0, 0), watermark_text, font=font1)
text_width = text_bbox[2] - text_bbox[0]
text_height = text_bbox[3] - text_bbox[1]

img_width, img_height = image1.size

x = img_width - text_width - 20
y = img_height - text_height - 20

draw1.text((x, y), watermark_text, fill=(255, 255, 255, 128), font=font1)

image1.save(os.path.join(output_folder, 'watermarked_1.jpg'))
image1.close()