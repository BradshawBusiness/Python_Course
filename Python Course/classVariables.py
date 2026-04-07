# class variable = shared among all instance of a class
#               Defined outside the constructor
#               Allowed you to chare data among all objects created from that class


class Student:                      #this is the class

    class_year = 2024               #these are class variables
    num_students = 0

    def __init__(self, name, age):          #this is the constructor
        self.name = name
        self.age = age
        Student.num_students += 1

student1 = Student('Spongebob', '30')
student2 = Student("Patrick", "35")
student3 = Student('Brad', '23')

print(f"There are {Student.num_students} students graduating in {Student.class_year}")
print(student1.name)
print(student2.name)
print(student3.name)



print(student1)         #if you don't tell is what part of student you want it just prints 
#                       the memory location of student1


