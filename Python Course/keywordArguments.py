# keyword arguments = an argument preceeded by an identifier
#           helps with readability
#           order of arguments doesn't matter
#           1. positional, 2. default, 3. KEYWORD, 4. arbitrary

def hello(greeting, title, firstName, lastName):
    print(f'{greeting} {title}{firstName} {lastName}')

hello("How's it going", lastName="Bradshaw", firstName="Grant", title="Dr.")       
#       these are identified by the keywords, so they don't have to be in position/order like positional arguments
#               if you are mixing in positional and keyword arguments, the positionals have to come first

