# collection = single 'variable' that is used to store multiple values
#       Lists = [] ordered and changeable - Duplicates OK
#       Sets = {} unordered and immutable, but ADD / REMOVE OK. No duplicates
#       Tuple = () ordered and unchangeable. Duplicates OK. FASTER

fruits = ['orange', 'apple', 'coconut']


fruits[0] = "pineapple"
fruits.append('kiwi')
fruits.remove('apple')
fruits.insert(0, 'blueberry')

fruits.sort()


for fruit in fruits:
    print(fruit)

