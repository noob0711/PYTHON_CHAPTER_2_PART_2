ch = int(input("Nhap so canh: "))

switch = {
    3: "Hinh tam giac",
    4: "Hinh chu nhat",
    5: "Hinh ngu giac",
    6: "Hinh luc giac",
    7: "Hinh that giac",
    8: "Hinh bat giac",
    9: "Hinh cuu giac",
    10: "Hinh thap giac"
}

print(switch.get(ch, "Khong nam trong pham vi (3 -> 10)"))