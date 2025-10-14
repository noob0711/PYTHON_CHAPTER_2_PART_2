a = []

while True:
    n = int(input("Nhập số: "))
    if n == 0:
        break
    a.append(n)

a.sort()

print("\nCác số sau khi sắp xếp:")
for i in a:
    print(i)
