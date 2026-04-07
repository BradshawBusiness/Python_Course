# super() function used in a child class to call methods from a parent class (superclass).
#               Allows you to extend the fucntionality of the inherited methods

class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled
    
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}") #tenary operator (so you don't have to write a giant if else stmt)

class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        print(f'The area of this cirlce is {3.14 * self.radius *self.radius}')     # this is called method overriding, this describe function will run/overide the parent describe function in 'class Shape'
        super().describe()          # here we can still access the parents version of 'def describe'

class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

circle = Circle('blue', True, 5)  #you can also use keyword arguments to make it more readable
#                                   cicle = Circle(color='blue', is_filled=True, radius=5)
square = Square(color='red', is_filled=False, width=6)
triangle = Triangle('yellow', True, 7, 3)

print(circle.color)
print(circle.radius)

print()

print(square.color)
print(square.width)
print(square.is_filled)

print()

print(f'this triangles width is {triangle.width}cm')
print(f'this triangles height is {triangle.height}cm')
print(f'this triangles color is {triangle.color}cm')

print()

triangle.describe()
square.describe()

print()

circle.describe()       # method overriding
