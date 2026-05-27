hidden = 69;

for i in range (1, 6):
    guess = int(input(f"Lượt đoán {i} - Nhập số của bạn: "));

    if (guess > hidden and i < 5):
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!");
    elif (guess < hidden and i < 5):
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!");
    elif (i == 5):
        print("Ôi không vẫn chưa chính xác")
        print("Bạn đã hết lượt chơi!");
    else:
        print("Chúc mừng! Bạn đã đoán chính xác mã số may mắn!");
        break;

    