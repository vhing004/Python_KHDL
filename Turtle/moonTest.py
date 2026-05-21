import turtle

# Thiết lập màn hình
screen = turtle.Screen()
screen.bgcolor("black")  # Màu nền đen để làm nổi bật mặt trăng

# Tạo đối tượng turtle
moon = turtle.Turtle()

# Tùy chỉnh tốc độ vẽ
moon.speed(0)

# Tạo hình tròn lớn để làm mặt trăng
moon.penup()
moon.goto(0, -200)  # Đưa vị trí của con trỏ xuống để vẽ hình tròn ở giữa màn hình
moon.pendown()

# Màu của mặt trăng
moon.color("lightyellow")  # Màu vàng nhạt

# Vẽ hình tròn mặt trăng
moon.begin_fill()
moon.circle(200)  # Bán kính của mặt trăng
moon.end_fill()

# Tạo hiệu ứng sáng tối của mặt trăng bằng cách vẽ thêm các vòng tròn khác
moon.color("white")
for i in range(5):
    moon.penup()
    moon.goto(0, -200 + (i * 20))
    moon.pendown()
    moon.circle(200 - (i * 20))

# Ẩn con trỏ sau khi vẽ xong
moon.hideturtle()

# Giữ cửa sổ turtle mở
turtle.done()
