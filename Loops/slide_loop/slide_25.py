# Menu Quán Trà Chanh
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

# In ra màn hình Menu quán:
def print_menu():
    for i, name in enumerate(menu, 1):
        print(f"{i}. {name['name']} - {name['price']} VND")

    print("----------------------------------------------------------")

# Thêm 1 đồ uống
def add_menu():
    appendName = input("Thêm 1 đồ uống bạn muốn: ")
    appendPrice = int(input("Nhập gía đồ uống:  "))

    menu.append({"name": appendName, "price": appendPrice})

    print_menu()

# Cho phép mua món và in ra hóa đơn:
def buy_menu():
    hoa_don = []
    total = 0
    while True:
        print_menu()
        choose = int(input("Nhập số thứ tự món bạn muốn mua: ")) - 1
        so_luong = int(input(f"Nhập số lượng cho {menu[choose]['name']}: "))

        # Tính tiền cho món được chọn
        ten_mon = menu[choose]["name"]
        gia_mon = menu[choose]["price"]
        thanh_tien = gia_mon * so_luong
        hoa_don.append({"ten": ten_mon, "so_luong": so_luong, "gia": gia_mon, "thanh_tien": thanh_tien})

        total += thanh_tien

        tiep_tuc = input("Bạn có muốn mua thêm món nữa không? (c/k): ").lower()
        if tiep_tuc != 'c':
            break

    # In hóa đơn
    print("------------- Hóa đơn -------------")
    for item in hoa_don:
        print(f"{item['ten']} x {item['so_luong']} - {item['gia']} VND/ly = {item['thanh_tien']} VND")
    print(f"Tổng số tiền: {total} VND")
    print("---------------------------------------")


# Hỏi muốn thêm món hay không
# Vòng lặp thêm món và in menu
while True:
    print_menu()
    add_menu()
    tiep_tuc_them_mon = input("Bạn có muốn thêm món nữa không? (c/k): ").lower()
    if tiep_tuc_them_mon != 'c':
        print("\nBây giờ bạn có thể chọn món để mua.")
        buy_menu()
        break