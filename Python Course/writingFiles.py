# Python writing files (.txt, .json, .csv)

#TXT
employees = ['Will', 'Blake', 'Chase', 'Katie']

test_data = 'I like burgers'

file_path = 'output.txt'

try:
    with open(file=file_path, mode='x') as file:          # 'w' mean we are wriging to the file         'x' will creat/write a file if it doesn't already exist
        file.write(test_data + "\n")                                                    #           'a' is for append 'r' is for read file
        print(f'txt file {file_path} was created')
except FileExistsError:
    print('that file already exists')


try:
    with open(file_path, 'a') as file:
        for employee in employees:
            file.write(employee + '\n')
except FileExistsError:
    print('that file exists')

#-----------------------------------------------------
import json
#JSON
person = {
    'name': 'Jonny',
    'age': 30,
    'job': 'cook'
}

new_file_path = 'output.json'

try:
    with open(new_file_path, 'x') as file:
        json.dump(person, file, indent=4)                   # the dump method converts out dictionary to a json sting\
        print(f'json file {new_file_path} was created')
except FileExistsError:
    print('that file exists')


#-----------------------CSV Files----------------------------
import csv

file3_path = 'spreadsheet.csv'

names = [
    ['Name', 'Age', 'Job'],
    ['Kelly', 26, 'Account Manager'],
    ['Garrett', 20, 'Unemployed'],
    ['Sandy', 40, 'Doctor']]

try:
    with open(file3_path, 'x', newline="") as file:
        writer = csv.writer(file)
        for row in names:
            writer.writerow(row)
        print(f'csv file {file3_path} was created')
except FileExistsError:
    print('that file exists')
