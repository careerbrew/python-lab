import csv

# course code lists (integers)
_cs = [5, 7]
_ca = [33, 34, 39, 44]

with open("hse_transfer.csv", "r", newline="") as file:
    reader = csv.reader(file)
    sl_no = 0
    for row in reader:
        if row[6]=="Course Code":#to skip header row
            continue

        if course_code in _cs:
            sl_no += 1
            print(sl_no, row[1], course_code)


