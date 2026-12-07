# Eng ver
# Rules: The computer will "think" of a random number between 1 and 100. Your task is to guess that number. After each guess, the computer will tell you whether your number is higher, lower, or equal to the secret number.

# Create a version that allows for a single game session with an unlimited number of guesses BEFORE building the upgraded version.

# Concepts to apply:
# - `import random`: To generate a random number.
# - `input()`: To receive the player's guess.
# - `int()`: To convert the user's input string into an integer.
# - `while` loop: To allow the player to make multiple guesses.
# - `if/elif/else` statements: To compare the guess and provide hints.

# Upgraded Version
# 1. Limit the number of guesses: The player is allowed a maximum of 7 guesses. If they fail to guess correctly within 7 attempts, they lose the game.
# 2. Play again: After winning or losing, ask the player if they would like to play again.
# -------------------------------------------------------------------------------------------------------------------------------------
# Vietnam ver

# Luật chơi: Máy tính sẽ "nghĩ" ra một số ngẫu nhiên từ 1 đến 100. Nhiệm vụ của bạn là đoán ra con số đó. Sau mỗi lần đoán, máy tính sẽ cho bạn biết con số của bạn lớn hơn, nhỏ hơn hay bằng con số bí mật.

# Làm phiên bản 1 lần chơi, vô hạn số lần đoán TRƯỚC KHI làm phiên bản nâng cấp

# Kiến thức vận dụng:
# - import random: Để tạo số ngẫu nhiên.
# - input(): Để nhận số người chơi đoán.
# - int(): Để chuyển đổi chuỗi nhập vào thành số nguyên.
# - Vòng lặp while: Để người chơi có thể đoán nhiều lần.
# - Câu lệnh if/elif/else: Để so sánh và đưa ra gợi ý.

# Phiên bản nâng cấp
# 1. Giới hạn số lần đoán: Người chơi chỉ được đoán tối đa 7 lần. Nếu hết 7 lần mà chưa đoán đúng, họ sẽ thua cuộc.
# 2. Chơi lại: Sau khi thắng hoặc thua, hỏi người chơi có muốn chơi lại không.

# Ver 3.0:
import random

def Ask():
    while True:
        p_again = input("Do you want to play again? ")

        if p_again == "No":
            return False
        elif p_again == "Yes":
            return True
        else:
            print (" Only type Yes or No")
    
while True:
    so = random.randint(1, 100)
    Result = False
    count = 0

    while Result == False and count < 7:
        doan = int(input(" Guess a number form 1 to 100: "))
        count += 1

        if doan > so:
            Result = False
            print(" Guess lower!")
        elif doan < so:
            print(" Guess higher!")
        elif doan == so:
            Result = True
            print(" You win!")
    if Result == False:
        print ("You loose! Your secret number was", so)

    if Ask() == False:
        print(" Thanks for playing!")
        break


