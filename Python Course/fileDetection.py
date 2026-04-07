# Python file detection

import os

file_path = 'test.txt'      # this is for retative file locations (i.e. its in this python course folder)
file2_path = 'TestFile/test2.txt'       #name_of_folder / name_of_file
# desktop_file_path = 'C:/Users/HP/Desktop/test.txt'    this is for file location on your computer

if os.path.exists(file2_path):
    print(f"The location '{file2_path}' exists")
else:
    print('That location does not exist')


if os.path.isfile(file_path):
    print("That is a file")
elif os.path.isdir(file_path):
    print('that is a directory')

if os.path.isfile('TestFile'):
    print("That is a file")
elif os.path.isdir('TestFile'):
    print('that is a directory')