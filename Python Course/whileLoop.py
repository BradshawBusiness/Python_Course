# while loop = execute some code while condition remains true

name = input('what is your name: ')

while name == "":
    print("you did not enter a name")
    name = input('what is your name: ')
print(f'hello {name}')