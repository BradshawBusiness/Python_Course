# *args =      allows you to pass multiple non-key arguments
# **kwargs =   allows you to pass mulitple keyword arguments
#               * unpacking operator
#               1. postional, 2. defautlt, 3. keyword, 4. ARBITRARY


# def add(*args):
#    total = 0
#    for arg in args:
#        total += arg
#    return total

# print(add(1, 4, 6))


def displayName(*names):
    for name in names:
        print(name, end=' ')

displayName('Grant', 'Herald', 'Squarepants')
print()

# **kwargs -------------

def printAddress(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')


print(printAddress(street='123 Verrazzano', 
                   city='Carrboro', 
                   state='NC', 
                   zipcode='27505'))


#   -------SHIPPING LABEL EXERCISE----------

def shippingLabel (*args, **kwargs):            # you have to put *args first before **kwargs since they are positional (keyword arguments always follow positional arguments)
    for arg in args:
        print(arg, end=' ')
    print()
    
    print(kwargs.get('street'))
    print(kwargs.get('city'))
    print(f"{kwargs.get('state')}, {kwargs.get('zipcode')}")

shippingLabel('Mr.', 'Grant', 'Brochip',
              street='124 Fake Steet',
              city='Charelston',
              state='SC',
              zipcode='27561')

