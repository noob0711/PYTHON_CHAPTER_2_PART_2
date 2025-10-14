a = []

print("Nhập các số nguyên (nhấn Enter để dừng):")
while True:
    n = input()
    if n == "":
        break
    a.append(int(n))

nega = []
zero = []
posi = []

for i in a:
    if i < 0:
        nega.append(i)
    elif i == 0:
        zero.append(i)
    else:
        posi.append(i)

print("\nKết quả:")
for i in nega:
    print(i)
for i in zero:
    print(i)
for i in posi:
    print(i)
