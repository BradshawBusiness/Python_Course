# if you want a list of all the string methods type help(str) and print this


name = input('what is your name: ')

nameLength = len(name)      # retuns the lenght of the string
result = name.find('a')     # finds the first occurance of that value
result = name.rfind('a')    # this find the LAST occurance of that value

# if python can't find that character it will return "-1"


capitalizeName = name.capitalize()  # this capitalizes the first letter
upperName = name.upper()
upperName = name.lower()

print(result)
print(upperName)


numStr = input('enter some numbers: ')
num = numStr.isdigit()              # returns t/f if a string only contains digits (decimals & commas dont work)
print(num)

# ^^^^^same thing with isalpha
charStr = input("input alphabetical characters: ")
chars = charStr.isalpha()               #           spaces return false

print(chars)


print(help(str))