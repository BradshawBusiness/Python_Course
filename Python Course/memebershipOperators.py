# memebership operators = used to test whether a value or variable is found in a sequence
#                       (string, list, tuple, set, dictionary)
#                       1. in
#                       2. not in


grades = {'Garrett': 'A',
          'Blake': 'A',
          'Josef': 'C',
          'Sandy': 'D'}

student = input('Enter a student name: ')

if student in grades:
    print(f"{student}'s grade is a {grades[student]}")
else:
    print(f'{student} was not found')


#-------------------------------

word = "PIZZA"


score = 0
win = len(word)


while score < win:
    letter = input('Guess a letter in the secret word (STOP to exit): ')
    letter = letter.upper()

    if letter in word:
        print(f'There is a {letter} in the word')
        score += 1
    elif letter == "STOP":
        break
    else:
        print(f'{letter} was not found in the word')

if score == win:
    print("You guessed the word right!!!")
else:
    print('You will get it next time, try again!')