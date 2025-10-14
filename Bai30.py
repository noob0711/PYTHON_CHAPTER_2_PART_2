def ktra(n):
    if (n % 400 == 0):
        print("Nam nhuan")
    elif (n % 4 == 0 and n % 100 != 0):
        print("Nam nhuan")
    else:
        print("Khong phai nam nhuan")

n = int(input("Nhap so nam: "))
ktra(n)