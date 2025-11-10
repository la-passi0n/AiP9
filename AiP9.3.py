from PIL import Image, ImageFilter, ImageEnhance
import os

output_folder = 'processed_images'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

img1 = Image.open('1.jpg')
filtered1 = img1.filter(ImageFilter.CONTOUR)
filtered1.save(os.path.join(output_folder, 'contour_1.jpg'))
img1.close()
filtered1.close()


img2 = Image.open('2.jpg')
filtered2 = img2.filter(ImageFilter.EMBOSS)
filtered2.save(os.path.join(output_folder, 'emboss_2.jpg'))
img2.close()
filtered2.close()

img3 = Image.open('3.jpg')
filtered3 = img3.filter(ImageFilter.FIND_EDGES)
filtered3.save(os.path.join(output_folder, 'edges_3.jpg'))
img3.close()
filtered3.close()


img4 = Image.open('4.jpg')
filtered4 = img4.filter(ImageFilter.SHARPEN)
filtered4.save(os.path.join(output_folder, 'sharp_4.jpg'))
img4.close()
filtered4.close()

img5 = Image.open('5.jpg')
filtered5 = img5.filter(ImageFilter.SMOOTH_MORE)
filtered5.save(os.path.join(output_folder, 'smooth_5.jpg'))
img5.close()
filtered5.close()


