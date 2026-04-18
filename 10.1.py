from PIL import Image
img = Image.open("22.jpg")
cropped=img.crop((50,50,400,300))
cropped.save('postcard.jpg')