def xuli(s, num):
    temp = ""

    for c in s:
        if ('A' <= c <= 'Z'):
            temp += chr((ord(c) - ord('A') + num) % 26 + ord('A'))
        elif ('a' <= c <= 'z'):
            temp += chr((ord(c) - ord('a') + num) % 26 + ord('a'))
        else:
            temp += c
    return temp

print("1. Ma hoa")
print("2. Giai ma")
n = int(input("Chon chuc nang: "))

s = input("Nhap tin nhan:")
m = int(input("Nhap so ki tu dich chuyen: "))

if (n == 1):
    print("Tin nhan da ma hoa: ", xuli(s, m))
elif (n == 2):
    print("Tin nhan da giai ma: ", xuli(s, -m))
else:
    print("Lua chon khong hop le")