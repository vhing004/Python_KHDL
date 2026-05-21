# price drink
nuoc_cam = 60
nuoc_ep_tao = 60
tra_tac = 60
sinh_to = 60
sua_tuoi = 60

# name drink
nuocCam = "nuoc cam"
nuocEpTao = "nuoc ep tao"
traTac = "tra tac"
sinhTo = "sinh to"
suaTuoi = "sua tuoi"

# name and num of drink
drink = str(input("Ban muon uong do uuong nao, hay order:"))
num = int(input("Ban muon mua bao nhieu:"))

if(drink == nuocCam) :
    print("Ban da order", nuocCam, "voi gia", nuoc_cam * num,"000 VND" )
if(drink == nuocEpTao) :
    print("Ban da order", nuocEpTao, " voi gia", nuoc_ep_tao * num,"000 VND" )
if(drink == traTac) :
    print("Ban da order", traTac, "voi gia", tra_tac * num,"000 VND" )
if(drink == sinhTo) :
    print("Ban da order", sinhTo, "voi gia", sinh_to * num,"000 VND" )
if(drink == suaTuoi) :
    print("Ban da order", suaTuoi, "voi gia", sua_tuoi * num,"000 VND" )
# if(drink !== nuocCam and drink !== sinhTo and drink !== suaTuoi and drink !== traTac and drink !== nuocEpTao) :
#     print("Xin loi chung toi ko co do uong ban order")