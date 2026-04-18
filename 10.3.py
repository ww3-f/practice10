from PIL import Image, ImageDraw, ImageFont

name = input("Введите имя: ")
img = Image.open("birthday.jpg")
draw = ImageDraw.Draw(img)
font = ImageFont.truetype("arial.ttf", size=40)
text = f"{name}, с днем рождения!"
draw.text((50, 50), text, fill="red", font=font)

img.save("greeting_card.png")