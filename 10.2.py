from PIL import Image
cards = { "день рождения":'bth.jpg', '8-е марта':'march.jpg', 'новый год':'ny.jpg'}
a = input('Введите праздник:(день рождения, 8-е марта, новый год)')
if a in cards:
    img=Image.open(cards[a])
    img.show()
else:
    print("такой открытки нет")