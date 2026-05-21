
quanlity = int(input("Ban muon nhap bao nhieu sinh vien: "))

dem = 0
students = []
for item in range(0, quanlity):
    name = input(f"Nhap ho va ten sinh vien {item + 1}: ").lower()
    # students[{'name'}] = name
    students.append(name)
    # print(students)

for i in range(0, len(students)):
    if(students[i] == 'vuong'):
        dem += 1
        print(f"Co {dem} hoc sinh ten vuong")
    else:
        print("Khong co ai ten vuong")
        