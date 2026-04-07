# Magic methods = Duder methods (double udnerscore) __init__, __str__, __eq__
#                   They are automatically called by many of Python's built-in operations.
#                   They allow developers to define or customize the behavior of objects

class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f'{self.title} by {self.author}'
    
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
    def __gt__(self, other):
        return f'{self.num_pages > other.num_pages}'


    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author


    def __getitem__(self, key):
        if key == 'title':
            return self.title
        elif key == 'author':
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"Key {key} was not found"


book1 = Book('The Hobbit', "JRR Tolkien", 310)
bookCopy = Book('The Hobbit', "JRR Tolkien", 210) 
book2 = Book('Harry Potter', "JK Rowling", 223)
book3 = Book('The Lion, the Witch and the Wardrobe', "CS Lewis", 172)

print(book1)
print(book1 == bookCopy)
print(book1 > book3)
print('Lion' in book3)
print('Rowling' in book3)

print(book1['title'])
print(book2['author'])
print(book3['num_pages'])


#see how you can customize behaviors of objects