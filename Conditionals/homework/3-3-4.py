gender = input("Gioi tinh cua ban:")
age = int(input("Tuoi cua ban:"))
height = int(input("Chieu cao cua ban:"))
weight = int(input("Can nang cua ban:"))
experience = int(input("Kinh nghiem cua ban:"))

if(gender == "woman") :
    if(30 < age < 40) :
        if(experience == 2) :
            if(height >= 160 and weight >= 50):
                print("Ban du tieu chuan")
            else:
                print("Ban chua du tieu chuan ve chieu cao or can nang")
        if(experience == 5) :
            if(height >= 155 and weight <= 45):
                print("Ban du tieu chuan")
            else:
                print("Ban ko du tieu chuan ve chieu cao or can nang")
    else:
        if(18 <= age <= 30):
            if(height >= 155 and weight <= 45):
                print("Ban du tieu chuan")
            else:
                print("Ban ko du tieu chuan ve chieu cao or can nang")
else:
    print("Xin loi chung toi chi xet Đàn Bà !!!!!")