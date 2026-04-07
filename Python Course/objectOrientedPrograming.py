
# object = a 'bundle' of related attributes (variables) and methods (functions)
#       Ex. phone, cup, book
#       You need a 'class' to create many objects

#   class = (bluepring) used to design the structure and layout of an object

from car import Car     # it is cleaner to put your classes/objects in a separate file to keep them from taking up space
                               


car1 = Car('Tesla', '2024', 'White', False)
car2 = Car('Corvette', '2025', 'blue', True)
car3 = Car('Mustang', '2017', 'yellow', True)

print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)

car1.drive()
car3.stop()

car2.describe()
car3.describe()



