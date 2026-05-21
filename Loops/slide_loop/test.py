menu = [
    {
        "name": "Trà chanh",
        "price": 15000
    },
    {
        "name": "Trà đào",
        "price": 25000
    },
    {
        "name": "Trà tắc",
        "price": 15000
    },
    {
        "name": "Trà đào cam xả",
        "price": 20000
    },
    {
        "name": "Trà sữa",
        "price": 35000
    },
]

def print_menu():
    print("-------------------Menu hiện tại của quán-------------------")
    for i, name in enumerate(menu, 1):
        print(f"{i}. {name['name']} - {name['price']} VND")
    print("----------------------------------------------------------")


def add_menu():
    newName = input("Them mon: ")
    newPrice = int(input("Them gia: "))
    menu.append({"name": newName, "price": newPrice})
    print_menu()


def add_bill():
    bills = []
    total = 0
    while True:
        print_menu()
        choice = int(input("Chọn món thứ: "))
        count = int(input("Số lượng muốn mua:"))
        
        ten_mon = menu[choice]['name']
        gia_tien = menu[choice]['price']

        thanh_tien = gia_tien * count

        bills.append({"name": ten_mon, "So luong": count, "Gia mon": gia_tien, "Thanh tien": thanh_tien})
        total += thanh_tien

        tiep_tuc = input("Bạn có muốn mua thêm món nữa không? (c/k): ").lower()
        if tiep_tuc != 'c':
            break
    # --------------------------
    print("\n-------------------Hóa đơn-------------------")
    for name in bills:
        print(f"{name['name']} x {name['So luong']} - {name['Gia mon']} VND/ly = {name['Thanh tien']} VND")
    print(f"Tổng số tiền: {total} VND")
    print("----------------------------------------------------")
    




while True:
    print_menu()
    add_menu()
    tiep_tuc_them_mon = input("Bạn có muốn thêm món nữa không? (c/k): ").lower()
    if(tiep_tuc_them_mon != 'c'):
        print("\nBây giờ bạn có thể chọn món để mua.")
        add_bill()
        break
    