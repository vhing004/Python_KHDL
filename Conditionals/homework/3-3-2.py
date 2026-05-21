import turtle

def ve_hinh_vuong():
    for _ in range(4):
        turtle.forward(100)
        turtle.left(90)

def ve_hinh_tam_giac():
    for _ in range(3):
        turtle.forward(100)
        turtle.left(120)

def ve_hinh_tron():
    turtle.circle(50)

hinh = input("Nhập hình muốn vẽ (vuong, tamgiac, tron): ").lower()

if hinh == "vuong":
    ve_hinh_vuong()
else:
    if hinh == "tamgiac":
        ve_hinh_tam_giac()
    else:
        if hinh == "tron":
            ve_hinh_tron()
        else:
            print("Hình không hợp lệ")

turtle.done()
