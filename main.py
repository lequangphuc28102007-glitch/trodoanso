
import random

secret_number = random.randint(1, 100)

guess_count = 0

while True:
    user_input = input("Nhập số bạn đoán: ")

    if not user_input.isdigit():
        print("Vui lòng nhập số nguyên hợp lệ!\n")
        continue

    guess_number = int(user_input)
    guess_count += 1

    if guess_number < secret_number:
        print("Số bạn đoán nhỏ hơn số bí mật.\n")

    elif guess_number > secret_number:
        print("Số bạn đoán lớn hơn số bí mật.\n")

    else:
        print(f"Chính xác! Bạn đã đoán đúng sau {guess_count} lần.")
        break