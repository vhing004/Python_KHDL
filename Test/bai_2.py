score = []
while True:
    num = int(input("Nhap so ban muon: "))
    ask = input("ban muon nhap them khong y/n?: ")
    score.append(num)
    if(ask != "y"):
        break

total = 0
for num in score:
    so_le = (num % 2 != 0)
    if(num % 2 != 0):
        total += num
    elif(so_le):
        print("Deo co so nao le ca dcmm m ngu a !!!")
        
print("Tong cac so le ban vua nhap la:", total)
