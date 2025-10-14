def avr(a, b, c):
    return (a + b + c) / 3

a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))
c = float(input("Nhập số thứ ba: "))
print("Giá trị trung bình:", round(avr(a, b, c), 2))

