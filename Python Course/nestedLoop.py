# Nested loop = a loop within another loop (outer, inner)
#       outer loop:
#           inner loop:

rows = int(input('enter number of rows: '))
columns = int(input('enter number of columns: '))
symbol = input('enter a symbol to use: ')


for y in range(rows):
    for x in range(columns):
        print(symbol, end = "")
    print()
