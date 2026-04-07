# class methods = allow operations related to the class itself
#               Take (cls) as the first parameter, which represents the class itself.

class Student:

    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    #INSTANCE METHOD    
    def get_info(self):
        return f'{self.name} {self.gpa}'

    @classmethod
    def get_count(cls):                             #when using class method you use "cls" 
        return f'total # of students: {cls.count}'    #            instead of "self"
    
    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"Average GPA: {cls.total_gpa / cls.count:.2f}"


student1 = Student("Spongebob", 3.2)
student2 = Student("Stark", 4.0)

print(Student.get_count())
print(Student.get_average_gpa())


