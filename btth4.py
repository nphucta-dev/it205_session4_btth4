luckyNumber = 79
count = 1
while True:
    if count > 5:
        print("Bạn đã hết lượt chơi chúc bạn may mắn lần sau\n")
        break
    number = int(input("Lượt đoán số " + str(count) + " - Nhập số của bạn: "))
    count += 1
    if number == luckyNumber:
        print("Chúc mừng! Bạn đã đoán chính xác mã số may mắn")
        break
    if number < luckyNumber:
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn!\n")
    else:
        print("Gợi ý: Số của bạn lớn hơn số may mắn!\n")
