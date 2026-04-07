# List comprehension = A concise way to create lists in python
#           compact and way easier to read than traditional loops
#           [expression for value in iterable if condition]


#___the hard way___

doubles = []
for x in range(1, 11):
    doubles.append(x * 2)
print(doubles)

#_____ Easier way _____

triples = [x * 3 for x in range(1, 11)]

print(triples)



fruits = ['apple', 'grape', 'kiwi', 'bannana']
fruits = [fruit.upper() for fruit in fruits]            # this is read as "for every fruit in fruits, uppercase the fruit"
print(fruits)

fruits = [char[0] for char in fruits]             # read as "for every char in fruits, get the firs index character"
print(fruits)



#------adding the IF condition-------
numbers = [1, -4, -7, 3, 8, 25, -32]
positiveNumbers = [num for num in numbers if num > 0]       # read as "for every num in numbers list, return num only if the num is greater than 0"
print(positiveNumbers)

negativeNumbers = [num for num in numbers if num < 0]
print(negativeNumbers)

evenNumbers = [num for num in numbers if num % 2 == 0]
print(evenNumbers)

positiveEvenNumbers = [num for num in numbers if num > 0 and num % 2 == 0]
print(positiveEvenNumbers)
