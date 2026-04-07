# logical operators = evaluate multiple conditions (and , or , not) ----> you litterally just use the words
sunny = True
raining = True
isApproved = True

if not isApproved:
    print('you are not approved')
else:
    print('you are approved')

if sunny and not raining:
    print('go outside')
else:
    print('stay inside')

if not sunny or raining:
    print('stay inside')
else: 
    print('its up to you')