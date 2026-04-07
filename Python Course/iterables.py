# iterable = object/collection that can return its elements one at a time,
#                   allowing it to be iterated over in a loop

numbers = [1, 2, 3, 4, 5]           # LISTS are considered iterables, a list contains elements (1, 2, etc)

for number in reversed(numbers):      # we give each element a temporary nickname 'number' 
    print(number, end=' ')                   # if you don't want it to print each element on a new line you the new line character; so each element/line starts after a space now not a new line
                                     #by default it is (end="\n")  --> meaning new line

print()                             # new line as well

                                    # TUPPLES are also iterable
amounts = (23, 42, 100, 68)

for element in amounts:
    print(element, end=' - ')


fruits = {'apple', 'orange', 'bannana', 'coconut'}

for fruit in fruits:                # SETS are not reversable
    print(fruit)

#------------------------

name = 'Bronny'

for character in name:
    print(character, end=' ')

print()


theDictionary = {'A': 1, 'B': 2, 'C': 3}

for element in theDictionary:               # this only returns the keys;     you need to use the .values to get the other stuff
    print(element)

for value in theDictionary.values():
    print(value)


for item in theDictionary.items():              # to get both you use the .items
    print(item)

#--------- another way of doing this -----------

for key, value in theDictionary.items():
    print(key, value)