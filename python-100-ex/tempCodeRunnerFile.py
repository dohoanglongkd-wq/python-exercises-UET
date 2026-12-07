# def top_bot(d):
#     print("*"*d)

# def mid (d, r):
#     for i in range (r-2):
#         print("*" + " "*(d-2) + "*")

# def main():
#     d, r = map(int, input().split())
#     top_bot(d)
#     mid(d, r)
#     top_bot(d)

# main()
# Not optimize when r = 2 or r = 1

def draw(d,r):
    for i in range (r):
        if d == 1:
            print("*")
        elif d <= 0 or r <= 0:
            print("d and r have to > 0")
            break
        elif i == 0 or i == r -1: #Check top or button
            print("*" *d)
        else:
            print("*" + " " *(d-2) +"*" )

def main():
    d, r = map(int, input().split())
    draw(d,r)

main()

