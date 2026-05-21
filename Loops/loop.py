
# import turtle

# t = turtle.Turtle()

# for i in range(0, 4):
#     t.forward(300)
#     t.left(90)

# turtle.done()

# for i in range(begin, end, step):
    # begin: bắt đầu từ...
    # end: kết thúc...
    # step: bước nhảy

drinks = ['sallad', 'carrot', 'apple meow meow', 'vodka', 'milk']
price = [23, 32, 45, 54, 60]

order = int(input("Ban muon nhap them bao nhieu do an:"))

if(order == 1):
    newDr = input("Them mon an: ")
    newPr = int(input("Them gia: "))
    drinks.append(newDr)
    price.append(newPr)
    for i in range(0, 5 + order):
        print(drinks[i],':', price[i])
elif(order > 1):
    for i in range(0, order):
        newDr = input(f"Them do an {i+1}: ")
        newPr = input(f"Them gia {i+1}: ")
        drinks.append(newDr)
        price.append(newPr)
        print(drinks,':', price)
