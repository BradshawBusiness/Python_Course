# default arguments exercise
import time

def count(end, start = 0):          # you have to put default arguments behind and positional arguments
    for x in range(start, end + 1):
        print(x)
        time.sleep(1)
    print('DONE!')

#count(0, 10)    most of the time the user will want a start of 0

count(10)
count(30, 25)