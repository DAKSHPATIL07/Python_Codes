import csv

with open(r"C:\Users\Daksh\Desktop\CODE\PYTHON CODES\Python CSV Dataset\countries.csv", newline='', encoding='utf-8') as csvfile:
    data = csv.reader(csvfile, delimiter=',')

    for row in data:
        print(' '.join(row))