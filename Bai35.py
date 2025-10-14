a = input("Nhập danh sách số nguyên: ").split()

print("Các số lẻ là:", end=" ")
for i in a:
    if int(i) % 2 != 0:
        print(i, end=" ")
