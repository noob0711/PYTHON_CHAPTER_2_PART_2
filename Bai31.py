def mahoa(s):
    temp = ""

    for c in s:
        if ('A' <= c <= 'Z'):
            temp += chr((ord(c) - ord('A') + 3) % 26 + ord('A'))
        elif ('a' <= c <= 'z'):
            temp += chr((ord(c) - ord('a') + 3) % 26 + ord('a'))
        else:
            temp += c
    return temp

s = input("Nhap tin nhan: ")
print("Tin nhan sau khi ma hoa: ", mahoa(s))