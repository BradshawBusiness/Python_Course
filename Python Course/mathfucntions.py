import math     # this is how you get useful additional math functions


# abs() - absolute value , max/min () - the max or minimum values

print(math.pi)
print(math.e)

result = math.sqrt(25)
print(result)

# rounding fucntions

print(round(4.6))

print(math.ceil(9.2))

print(math.floor(11.8))

radius = float(input("Enter the radius of a circle to calculate the circumfrence: "))
circum = 2*math.pi*radius
print(f'the circumfrence is {round(circum, 2)}')            #this rounds the the nearest 2 decimal places

radius2 = float(input('Enter the radius of a circle to calcualte the area: '))
area = math.pi * pow(radius2, 2)
print(f'the area of the circle is {round(area, 3)}')



