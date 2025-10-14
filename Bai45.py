def first_five_squares():
    squares = []
    for i in range(1, 21):
        squares.append(i ** 2)

    first_five = squares[:5]
    print("Danh sách đầy đủ:", squares)
    print("5 phần tử đầu tiên:", first_five)


first_five_squares()
