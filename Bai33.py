s = input("Nhap chuoi: ")
s_clean = s.replace(" ", "").lower()

l = 0
r = len(s_clean) - 1
ktra = True

while l < r:
    if s_clean[l] != s_clean[r]:
        ktra = False
        break
    l += 1
    r -= 1

if ktra:
    print("Là chuỗi Palindrome")
else:
    print("Không phải chuỗi Palindrome")
