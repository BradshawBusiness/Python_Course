# match-case statements - aka (switch) = alternative to using many elif statements
#                                           execute some code if the value matches the case
#                                           Benefits: cleaner and syntax is more readible

# EX:
# def dayOfWeek(day):
#     if day == 1:
#       return "sunday"
#     elif day == 2:
#       return "monday"
# etc....


def dayoftheweek(day):
    match day:
        case 1:
            return "Monday"
        case 2:
            return "Tuesday"
        case 3:
            return "Wednesday"
        case 4:
            return "Thursday"
        case _:
            return "This is not a day of the week"
        
print(dayoftheweek(1))


def weekend(day):
    match day:
        case 'Sunday' | 'Saturday':
            return True
        case 'Monday' | 'Tuesday' | 'Wednesday' | 'Thursday' | 'Friday':
            return False
        case _:
            return "This is not a day of the week"
        
print(weekend("Wednesday"))