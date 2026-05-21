import turtle
moon = turtle.Turtle()
# Thiết lập màn hình
screen = turtle.Screen()
screen.bgcolor("black")  # Màu nền đen để làm nổi bật mặt trăng

# Tạo hình tròn lớn để làm mặt trăng
moon.penup()
moon.goto(0, -200)  # Đưa vị trí của con trỏ xuống để vẽ hình tròn ở giữa màn hình
moon.pendown()

# màu trăng
moon.color("#FCF4A3")
moon.begin_fill()
moon.circle(200)  # Bán kính của mặt trăng
moon.end_fill()
# ẩn chuột
moon.hideturtle()
turtle.done()