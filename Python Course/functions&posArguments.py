# functions = def
# return = statement used to end a fucntion and send a result back to a caller


def happyBirthday(name, age):
    print('happy birthday')
    print(f'happy birthday dear {name}')
    print(f'happy birthday to you, you are {age}')

happyBirthday("Brandon", 20)
happyBirthday("Steve", 30)
happyBirthday("Craig", 40)


def displayInvoice(username, amount, dueDate):
    print(f'Hellow {username}')
    print(f'Your amount is ${amount:.2f}')
    print(f'This is due on {dueDate}')

displayInvoice("Grant", 2800, "02/08")


def add(x, y):
    z = x + y
    return z

print(add(1, 3))


def createName(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

fullName = createName('grant', 'bradshaw')
print(fullName)
