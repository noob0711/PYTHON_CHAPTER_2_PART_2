def facto(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

n = int(input("Nhập số n: "))

output = []
for i in range(1, n + 1):
    output.append(str(facto(i)))

print(", ".join(output))
