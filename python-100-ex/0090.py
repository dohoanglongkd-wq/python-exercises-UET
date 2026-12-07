def caculate(x, ak, nk):
    return ak * x**nk


def rcv_aknk(k, x):
    sum_pair = 0

    for i in range(k):
        ak, nk = map(int, input().split())
        sum_pair += caculate(x, ak, nk)
    return sum_pair


def main():
    k, x = map(int, input().split())
    print(rcv_aknk(k, x))


main()
