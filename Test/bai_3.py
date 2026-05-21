info = [
    {
        "name": "Vu Minh Hao",
        "address": "Nam Dinh"
    },
    {
        "name": "Vu Minh Thu",
        "address": "Binh Dinh"
    },
    {
        "name": "Nguyen Ba Hao",
        "address": "Bac Ninh"
    },
    {
        "name": "Vu Thi Thao Van",
        "address": "Nam Dinh"
    },
    {
        "name": "Dinh Vu Duong",
        "address": "Nam Dinh"
    },
    {
        "name": "Nguyen Thi Hao",
        "address": "Ha Noi"
    },
    {
        "name": "Nguyen Dinh Vuong",
        "address": "Nam Dinh"
    },
    {
        "name": "Pham Thi Nhu",
        "address": "Nam Dinh"
    },
]
dem = 0
for i, in4 in enumerate(info, 1):
    # print(in4)
    # print(f"{i}.  {in4['name']} - {in4['address']}")
    if(in4["address"] == "Nam Dinh"):
        print(f"Nhung ban que nam dinh la: {in4['name']}")
        dem +=1

print(f"Co {dem} ban que ow Nam Dinh")
