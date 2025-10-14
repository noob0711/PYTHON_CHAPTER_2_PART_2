def ktra(a, b, c):
    return (a + b > c) and (b + c > a) and (c + a > b)

def phanloai(a, b, c):
    if not ktra(a, b, c):
        return "Khong the tao thanh tam giac"
    if (a == b and b == c):
        return "Tam giac deu"
    if (a == b or b == c or a == c):
        return "Tam giac can"
    return "Tam giac thuong"


a = int(input("Nhap do dai canh a: "))
b = int(input("Nhap do dai canh b: "))
c = int(input("Nhap do dai canh c: "))

if (a <= 0 or b <= 0 or c <= 0):
    print("Do dai phai lon hon 0")
else:
    print(phanloai(a, b, c))