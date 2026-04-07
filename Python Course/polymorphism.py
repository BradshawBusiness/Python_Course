# Polymoirphism = Greek word that means to 'have many forms or faces'
#           Poly = many
#           Morphe = Form

#           TWO WAYS TO ACHIEVE POLYMORPHISM
#           1. Inheritance = An object could be treated of the same type as a parent class
#           2. 'Duck typing' = Object must have necessary attributes/methods

from abc import ABC, abstractmethod

class Shape:
    
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius, name):
        self.radius = radius
        super().__init__(name)

    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side, name):
        self.side = side
        super().__init__(name)

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height, name):
        self.base = base
        self.height = height
        super().__init__(name)

    def area(self):
        return self.base * self.height * 0.5
    
class Pizza(Circle):
    def __init__(self, topping, radius, name):
        self.topping = topping
        super().__init__(radius, name)

shapes = [Circle(4, 'Circle'), Square(5, 'Square'), Triangle(6, 7, 'Triangle'), Pizza('pepperoni', 4, "Pizza")]

for shape in shapes:
    print(f'The area of the {shape.name} is {shape.area()}')