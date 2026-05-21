def nhap_tinh_diem(danh_sach_mon_hoc):
    diems = {}
    total = 0
    for mon_hoc in danh_sach_mon_hoc:
        diem = float(input(f"Nhap diem mon hoc {mon_hoc}: "))
        diems['mon_hoc'] = diem
        total += diem
    print(total)

# nhap_tinh_diem()
def tao_danh_sach_mon_hoc():
    mon_hocs = []
    so_mon = int(input("Nhap so mon hoc: "))
    for i in range(0, so_mon):
        mon_hoc = input(f"Nhap mon hoc {i + 1}: ")
        mon_hocs.append(mon_hoc)
    return mon_hocs

danh_sach_mon_hoc = tao_danh_sach_mon_hoc()
nhap_tinh_diem(danh_sach_mon_hoc)


def in_mon_hoc(danh_sach_mon_hoc):
    i = 0 
    print("------------------------")
    for monhoc in danh_sach_mon_hoc:
        print(f"Mon hoc thu {i + 1}: {monhoc}")

in_mon_hoc(danh_sach_mon_hoc)