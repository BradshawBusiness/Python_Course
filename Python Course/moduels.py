# modules = file containing code you want to include in your program
#                   use 'import' to include a module (built-in or your own)
#                   useful to break up large program into reusable separate files

#       exc, the math, time, etc


import math
import math as m
from math import pi


print(math.pi)
print(m.pi)
print(pi)


import moduelEX

answer = moduelEX.cubePI
print(answer)

solution = moduelEX.sqPI
print(solution)

#   Vairable scope = where a variable is visable and accessable 
#   scope resoultion = (LEGB)  Local -> Enclosed -> Global -> Built in
#               works likes order of operations


#Local
def func1():
    x = 1
    print(x)

#Enclosed
def function1():
    x = 1
    def function2 ():
        x = 2
        print(x)

#Global
x = 4

#Built-In
from math import e
print(e)