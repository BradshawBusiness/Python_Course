


def showBalance (balance):
    print(f'Your balance is ${balance:.2f}')

def deposite ():
    amount = float(input('Enter an amount to be deposited: '))

    if amount < 0:
        print('that is not a valid amount')
        return 0
    else:
        return amount

def withdraw (balance):
    amount = float(input('Enter amount to be withdrawn: '))

    if amount > balance:
        print("Insufficient Funds")
        return 0
    elif amount < 0:
        print('Amount must be greater than 0')
        return 0
    else:
        return amount


def main():
    balance = 0
    isRunning = True

    while isRunning:
        print("********* Banking Program ***********")
        print("Options: \n 1. Show Balance \n 2. Deposite \n 3. Withdraw \n 4. Exit")
        print('     **************************')
        choice = input('Enter your choice (1-4): ')
        print('------------------------------')
        print('------------------------------')
        print('------------------------------')

        if choice == '1':
            showBalance(balance)
        elif choice == '2':
            balance += deposite()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            isRunning = False
        else:
            print('That is not a valid choice') 

    print('You are done! Have a great day.')

if __name__ == "__main__":
    main()