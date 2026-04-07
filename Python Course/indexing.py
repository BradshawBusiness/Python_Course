#indexing = allows you to access elements of a sequence using [] 
#                   [start : end : step]


creditNum = "1234-5638-9783-3456"


print(creditNum[0])
print(creditNum[0:4])           # ending index is exclusive the starting index is inclusive
print(creditNum[::2])       # this prints every second character

lastDig = creditNum[-4:]
print(f'xxxx-xxxx-xxxx-{lastDig}')

creditNum = creditNum[::-1]         #this will reverse the sring
print(creditNum)