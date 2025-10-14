n = int(input("Nhập số thập phân: "))

if n == 0:
    print("0")
else:
    bin = ""
    temp = n
    while temp > 0:
        bin = str(temp % 2) + bin
        temp //= 2

    print(f"Số {n} ở hệ nhị phân là:", bin)
