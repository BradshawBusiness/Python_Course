# default arguments = a default value for certain parameters
#           default is used when that argument is omitted
#           make fucntions more flexible and reduces number of arguments
#           1. positional, 2. DEFAULT, 3. keyword, 4. arbitrary


#def netPrice(listPrice, discount, salesTax):
    #return listPrice * (1 - discount) * (1 + salesTax)

# print(netPrice(500, 0, 0.05))   ----------- what if the discount and tax are almost always the same value

def netPrice(listPrice, discount = 0, salesTax = 0.05):
    return listPrice * (1 - discount) * (1 + salesTax)

print(netPrice(500))

print(netPrice(500, 0.1))           # if the customer has a 10% coupon then we can change the default