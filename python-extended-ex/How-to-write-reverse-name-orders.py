#   Viết chương trình nhập vào tên 3 người từ bàn phím.
#In ra màn hình tên theo thứ tự đảo ngược.
#VD: input ("Bob Alice Helen") thì output: ("Hi Helen, Alice and Bob.")

def reverse_name_order():
    names = list(map(str, input().split()))
    names.reverse()
    return "Hi " + names[0] + ", " + " and ".join(names[1:]) + ". "

print (reverse_name_order())