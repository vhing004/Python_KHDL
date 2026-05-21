
import turtle
shape = input("Ban muon ve hinh gi:")
hcn = turtle.Turtle()

if(shape == "hcn"):
    hcnCD = int(input("Nhap chieu dai ban muon:"))
    hcnCR = int(input("Nhap chieu rong ban muon:"))
    hcn.forward(hcnCD)
    hcn.left(90)
    hcn.forward(hcnCR)
    hcn.left(90)
    hcn.forward(hcnCD) 
    hcn.left(90)
    hcn.forward(hcnCR)
    turtle.done()
    print("Hinh chu nhat da ve xong")

if(shape == "tam giac"):
    tg = int(input("Nhap do dai ban muon:"))
    hcn.forward(tg)
    hcn.left(120)
    hcn.forward(tg)
    hcn.left(120)
    hcn.forward(tg)
    turtle.done()
    print("Hinh tam giac da ve xong")

if(shape == 'hinh vuong'):
    hv = int(input("Nhap do dai ban muon:"))
    hcn.forward(hv)
    hcn.left(90)
    hcn.forward(hv)
    hcn.left(90)
    hcn.forward(hv)
    hcn.left(90)
    hcn.forward(hv)
    turtle.done()
    print("Hinh vuong da ve xong")

if(shape == "hinh tron"):
    r = int(input("Nhap ban kinh r:"))
    hcn.circle(r)
    turtle.done()
    print("ban da ve hinh tron")