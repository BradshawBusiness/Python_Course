# exception = an event that interrupts the flow of a program
#   (ZeroDivisionError, TypeError, ValueError)
#       1. try, 2. except, 3. finally


# try:
    # try some code
# except:
    # Handle an exeception
# finally:
    # do some clean up

try:
    number = int(input('Enter a number: '))
    print(1 / number)
except ZeroDivisionError:
    print("You can't divid by zero")
except ValueError:
    print('Enter only numbers please')
except Exception:
    print('something went wrong')
finally:
    print('doing some cleanup here')