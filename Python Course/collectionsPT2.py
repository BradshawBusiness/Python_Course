# 2d lists, great for matrix tables / excel spread sheets

fruits = ['apple', 'orange', 'bannana', 'coconut']
vegetables = ['celery', 'carrots', 'potatoes']              # these are one dimensional lists
meats = ['chicken', 'fish', 'turkey']

groceries = [fruits, vegetables, meats]         # 2D list

print(groceries)
print(groceries[0])
print(groceries[0][3])

for collection in groceries:
    for food in collection:
        print(food)



numPad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ('*', 0, '#'))
for row in numPad:
    for num in row:
        print(num, end = " ")
    print()