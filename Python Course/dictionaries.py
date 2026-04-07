# dictionary = a colletion of {Key: Value} pairs
#                   ordered and changable, NO duplicates


capitals = {"USA": "Washington D.C.",
           'India': 'New Dehli',
           'China': 'Beijing'}

request = input('enter a country: ')

if capitals.get(request):
    print('That captial exists')
else: 
    print('that capital doesnt exist')


capitals.update({'Germany': 'Berlin'})      #you can add keys and values
capitals.update({'USA': 'Detroit'})         #you can EDIT existing keys
capitals.pop("USA")                 # this is how you REMOVE a key
print(capitals)

capitals.popitem()          # this removes the last added key
print(capitals)

capitals.update({"Canada": 'Toronto',
                'Japan': 'Tokyo'})

for value in capitals.values():
    print(value)


for key, value in capitals.items():
    print(f'{key}: {value}')

