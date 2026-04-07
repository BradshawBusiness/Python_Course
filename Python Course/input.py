# input - a fucntion that allows us to get user input from the terminal
#                   input returns this information as a string

age = int(input("what is your age? "))

age = 40 - age
print(f'you will be 40 in {age} years')


# augmented assignment operator - a shorthand way to update the value of a variable
x = 5
#    '%' is the modulous operation, it gets the remainder

x = x % 3       #     this means 5/3 and it will return the remainder


x = x + 2
x += 2 #shorter version

x = x * 3
x *= 3 #shorter version

x = x / 4
x /= 4 # shorter version

# to the power if is '**' exponent
x = x ** 2                      #this is x to the power of 2
x **= 2
