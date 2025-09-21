print('===============')
print('Area Calculator')
print('===============')

a = int (input('1) Triangle\n'
'2) Rectangle\n'
'3) Square\n'
'4) Circle\n'
'5) Quit\n'
'Which shape: '))

if (a == 1):
    h = float(input('Height?'))
    b = float(input('Base?'))
    triangle = (h * b)/2
    print(f'Area of Triangle is {triangle}')
elif (a == 2):
    l = float(input('Length?'))
    w = float(input('Width?'))
    rectangle = l * w
    print(f'Area of Rectangle is {rectangle}')
elif (a == 3):
    side = float(input('Length?'))
    square = side * side
    print(f'Area of Square is {square}')
if (a == 4):
    r = float(input('Radius?'))
    circle = 3.14*(r**2)
    print(f'Area of Circle is {circle}')
else:
    quit