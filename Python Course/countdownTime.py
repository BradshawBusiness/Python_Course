import time

clock = int(input("Set timer: "))

print(clock)
for x in reversed(range(0, clock)):
    if x == 0:
        time.sleep(1)
        print(x)
        print('Times Up!')
    else: 
        time.sleep(1)
        print(x)