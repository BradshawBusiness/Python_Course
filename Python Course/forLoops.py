# for loop will execute a block of code for a fixed number of times
#           you can iterate over a range, string, sequence, etc.

for x in reversed(range(1, 11)):
    print(x)

print("Happy New Year!")

for x in range (1, 18):
    if x == 13:
        continue
    else:
        print(x)