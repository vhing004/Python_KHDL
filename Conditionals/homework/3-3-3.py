menu = {
    "cafe": 20000,
    "tra_sua": 25000,
    "nuoc_cam": 30000,
    "nuoc_loc": 10000,
    "soda": 15000
}

do_uong = input("Nhập đồ uống bạn muốn (cafe, tra_sua, nuoc_cam, nuoc_loc, soda): ").lower()
so_luong = int(input("Nhập số lượng: "))

if do_uong == "cafe":
    tong_tien = so_luong * menu["cafe"]
    print(f"Bạn đã chọn {so_luong} cafe. Tổng tiền: {tong_tien} VND")
else:
    if do_uong == "tra_sua":
        tong_tien = so_luong * menu["tra_sua"]
        print(f"Bạn đã chọn {so_luong} trà sữa. Tổng tiền: {tong_tien} VND")
    else:
        if do_uong == "nuoc_cam":
            tong_tien = so_luong * menu["nuoc_cam"]
            print(f"Bạn đã chọn {so_luong} nước cam. Tổng tiền: {tong_tien} VND")
        else:
            if do_uong == "nuoc_loc":
                tong_tien = so_luong * menu["nuoc_loc"]
                print(f"Bạn đã chọn {so_luong} nước lọc. Tổng tiền: {tong_tien} VND")
            else:
                if do_uong == "soda":
                    tong_tien = so_luong * menu["soda"]
                    print(f"Bạn đã chọn {so_luong} soda. Tổng tiền: {tong_tien} VND")
                else:
                    print("Đồ uống không có trong menu.")
