def is_prime(k):
    if k <= 1:
        return False
    if k == 2 or k == 3:
        return True
    if k % 2 == 0 or k % 3 == 0:
        return False
    i = 5
    while i * i <= k:
        if k % i == 0 or k % (i + 2) == 0:
            return False
        i += 6
    return True

n = int(input("Nhap mot so nguyen: "))
if is_prime(n):
    print(n, "la so nguyen to")
else:
    print(n, "khong la so nguyen to")