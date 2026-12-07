def ham_dis (a,b):
    x = a ^ b
    count = 0 

    while x > 0:
        if x & 1:
            count += 1
        x = x >> 1

    return count

def hamming_dis (a, b):
    x = a ^b
    return bin(x).count("1") 
#AI explain: Bin là mã phiên dịch sang binary, dịch xong trả về str, 0b = báo đây là chuỗi nhị phân
# Còn count ở đây có chức năng đếm str con xuất hiện bao lần.

#AI optimize:
def ham_distance (a, b):
    x =a^b
    return (x).bit_count()