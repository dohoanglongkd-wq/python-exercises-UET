# Cho một khối Rubik có độ dài cạnh là n, hãy trả về số lượng miếng dán riêng lẻ cần thiết để bao phủ toàn bộ khối lập phương. Ví dụ, khối rubic có độ dài cạnh là 1 cần 6 miếng dán riêng lẻ. (Lưu ý: một khối rubic có 6 mặt)

# -------------------------------------------------------------------------------------------------------------------------------------
# For a Rubik's cube with edge length n, return the number of individual stickers needed to cover the entire cube. For example, a Rubik's cube with edge length 1 needs 6 individual stickers. (Note: a Rubik's cube has 6 faces)

n = int(input())
print(n*n*6)