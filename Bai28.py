s = input("Nhap thang: ")

switch = {
    "Thang 1":31,
    "Thang 2": "28 hoac 29",
    "Thang 3":31,
    "Thang 4":30,
    "Thang 5":31,
    "Thang 6":30,
    "Thang 7":31,
    "Thang 8":31,
    "Thang 9":30,
    "Thang 10":31,
    "Thang 11":30,
    "Thang 12":31,
}

print(switch.get(s, "Thang khong dung"))