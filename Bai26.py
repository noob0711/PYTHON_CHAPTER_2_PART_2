ch = input("Nhap 1 chu cai: ")[0]
if ch in {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}:
    print("Khong phai chu cai")
elif ch.lower() in {"u", "i", "o", "e", "a"}:
    print("La nguyen am")
elif ch.lower == "y":
    print("Co the la nguyen am hoac phu am")
else: print("La phu am")