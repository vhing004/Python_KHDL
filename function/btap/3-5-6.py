# # bai 1
# list = [1,2,3,4,5,6,7,8,9]

# def quanlity_ele(list):
#     i = 0
#     for _ in list:
#         i += 1
#     return i
    
# count = quanlity_ele(list)
# print(f"Co {count} phan tu trong mang list !")


# # bai 2
# def test(num):
#     if(0 < num < 9):
#         print("OK !!!")
#     else:
#         print("Ban da nhap sai !!!")

# num = int(input("Nhap 1 so ban muon: "))
# testNum  = test(num)
# print(testNum)

# bai 3
# lists = [1,3,5,2,8,6,7,0]

# def sort(list):
#     n = len(list)
#     for i in range(n):
#         for j in range(0, n - i - 1):
#             if(list[j] > list[j + 1]):
#                 list[j] ,list[j + 1] = list[j + 1], list[j]
#     return list

# sortList = sort(lists)
# print("Mang kist sau khi sap xep", sortList)

def test(message, items = 2):
    for item  in range(items):
        print(f"{message} lan {item}")

test("Alo aloa lo", 3)