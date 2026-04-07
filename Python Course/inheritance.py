# inheritance = allows a class to inherit attributes and methods from another class
#               Helps with code resuability and extensibility
#               class Child(Parent)



class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f'{self.name} is eating')

    def sleep(self):
        print(f'{self.name} is sleeping')


class Dog(Animal):              # the () are an inheritance list and you place what class of
    pass                        # attributes you want it to inherite

class Cat(Animal):
    pass

class Mouse(Animal):
    pass

dog = Dog("Scooby")
cat = Cat("Garfeild")
mouse = Mouse("Jerry")


dog.sleep()
cat.eat()