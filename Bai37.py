a = []

print("Nhập từng từ (nhấn Enter để dừng):")
while True:
    s = input()
    if s == "":
        break
    if s not in a:
        a.append(s)

print("\nCác từ sau khi loại bỏ trùng:")
for i in a:
    print(i)
