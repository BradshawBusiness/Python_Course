#  SLOT MACHING GAME!

import random
import time

def spin_row():
    symbols = ['🍉', '7️⃣', '⭐', '🍒']
                                                                    #use list comprehension insead of this
    return [random.choice(symbols) for symbol in range(3)]          #results = []
                                                                    #for symbol in range(3):
                                                                    #    results.append(random.choice(symbols))
                                                                    #return results


def print_row(row):
    for sym in row:
        print(f"{sym} ", end=" ", flush=True)
        time.sleep(1.5)
    print()


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '⭐':
            return bet * 5
        elif row[0] == '7️⃣':
            return bet * 7
        elif row[0] == '🍉':
            return bet * 2
    return 0

def main():
    balance = 100

    print('***************************************')
    print("Welcome to the Python slot machine game")
    print('Symbols: 🍉 7️⃣ ⭐ 🍒')
    print('***************************************')
    
    while balance > 0:
        print(f'Current balance: ${balance:.2f}')

        bet = input('Place your bet amount: ')

        if not bet.isdigit():
            print("!!Enter a valid number!!")
            continue
        
        bet = float(bet)

        if bet > balance:
            print('!!Insufficient funds!!')
            continue
        elif bet <= 0:
            print('Bet must be greater then 0')
            continue
        else:
            balance -= bet
            
        row = spin_row()
        print('Spinning...\n')
        time.sleep(1.5)
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0: 
            print(f'You won ${payout:.2f}!!!!!')
        else:
            print("Sorry you lost that rount")
        
        balance += payout

        play_again = input("Do you want to spin again? (Y/N): ").upper()

        if play_again != 'Y':
            print("********************************************")
            print(f'Game Over! Your final balance is ${balance:.2f}')
            print("********************************************")
            break
            

        if balance == 0:
            resetFunds = input('Looks like you are all out of money, would you like some more? (Y/N): ').upper()
                
            if resetFunds == "Y":
                balance += 100
            else:
                print("********************************************")
                print(f'Game Over! Your final balance is ${balance:.2f}')
                print("********************************************")
                break
            


if __name__ == '__main__':
    main()