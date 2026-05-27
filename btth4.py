luckyNumber = 79
while True:
    number = int(input("Lượt đoán số 1 - Nhập số của bạn: "))
    if number == luckyNumber:
        print("Chúc mừng! Bạn đã đoán chính xác mã số may mắn")
        break
    if number < luckyNumber:
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn!\n")
    else:
        print("Gợi ý: Số của bạn lớn hơn số may mắn!\n")
