# menu = {
#     "food": {
#         "chicken": 39000,
#         "fish": 30000,
#         "meat": 40000
#     },
#     "drink": {
#         "orange juice": 20000,
#         "lemon tea": 15000,
#         "apple juice": 40000
#     },
#     "breakfast": {
#         "bimbim": 5000,
#         "potato bimbim": 15000,
#         "candy": 2000
#     }
# }


# for item in menu:
#     print(item)
#     for index in menu[item]:
#         print(index, menu[item][index])


students = {
    '1': {
        'name': 'John',
        'grade': {
            'math': 9,
            'science': 8,
            'physical':  7
        }
    },
    '2': {
        'name': 'Cena',
        'grade': {
            'math': 6,
            'science': 10,
            'physical':  4
        }
    },
    '3': {
        'name': 'July',
        'grade': {
            'math': 5,
            'science': 4,
            'physical':  3
        }
    },
}

# tinh diem trung binh
for member in students:
    diemtb = 0
    for score in students[member]['grade']:
        diemtb += students[member]['grade'][score]
    diemtb = diemtb/3
    # diemtb = diemtb / len(students[member]['grade'])
    students[member]['diemtb'] = diemtb

# in thong tin hoc sinh
for student in students:
    print(f"------------Hoc sinh id: {student}------------")
    print(f"Ten hoc sinh: {students[student]['name']}")
    print("--------------------------------------------------")
    for grade in students[student]['grade']:
        print(f"{grade}: {students[student]['grade'][grade]}")
    # print(f"Diem toan: {students[student]['grade']['math']}")
    # print(f"Diem khoa hoc: {students[student]['grade']['science']}")
    # print(f"Diem ly: {students[student]['grade']['physical']}")
    print(f"Diem trung binh: {students[student]['diemtb']}")
    print("--------------------------------------------------")
