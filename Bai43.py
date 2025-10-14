def xuli(s1, s2):
    if len(s1) > len(s2):
        print("Chuỗi dài hơn là:", s1)
    elif len(s2) > len(s1):
        print("Chuỗi dài hơn là:", s2)
    else:
        print("Hai chuỗi có độ dài bằng nhau:")
        print(s1)
        print(s2)

str1 = input("Nhập chuỗi 1: ")
str2 = input("Nhập chuỗi 2: ")

xuli(str1, str2)
