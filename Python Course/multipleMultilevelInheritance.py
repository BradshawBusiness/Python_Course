# multiple inheritance = inherit from more than one parent class
#                               C(A, B)

# multilevel inheritance = inherit form a parent which inherits from another parent
#                                       C(B) <- B(A) <- A


class Animal:                           # this is a parent class for Prey and Predator
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f' {self.name} is eatting')
    def sleep(self):
        print(f' {self.name} is sleeping')

class Prey(Animal):                     # this is our parent class
    def flee(self):
        print(f'{self.name} is fleeing')

class Predator(Animal):                     #this is also our parent class
    def hunt(self):
        print(f'{self.name} is hunting')

class Rabbit(Prey):             #child
    pass

class Hawk(Predator):               #child
    pass

class Fish(Prey, Predator):             # see how fish inhereit multiple classes  (also child class)
    pass


#       LvL
# prey and predator inherit everything the animal class has meaning that all the classes
# that are prey and predator also inherit the animal class

#       LvL
# rabbit, hawk, and fish inhereit the prey or predator classes functions and the animal functions

#       LvL
# now rabbit, hawk, and fish also have their own specific fucntions

rabbit = Rabbit('Tony')
fish = Fish('Nemo')
hawk = Hawk('Bob')


rabbit.eat()
fish.sleep()
hawk.hunt()



