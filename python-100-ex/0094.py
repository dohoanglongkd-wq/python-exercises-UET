# Tu so = numerator, Mau so = denominator
# UCNN = Least Common Divisor - LCDivisor

def caculate(n1, d1, n2, d2):
    sumtt = (n1*d2 + n2*d1, d1*d2)
    minortr = (n1*d2 - n2*d1, d1*d2)
    multinh = (n1*n2, d1*d2)
    dvdch = (n1*d2, n2*d1)
    return sumtt, minortr, multinh, dvdch

def gcd(n, d):
    while d!=0:
        n, d = d, n%d
    return abs(n)

def mixed_num(n, d):
    if d== 0:
        return "d have to != 0"

    ucln = gcd(n, d)
    n = n//ucln
    d = d//ucln
    dau = ""

    if n*d<0:
        dau ="-"

    nguyen = abs(n) // abs(d)
    du = abs(n) % abs(d)

    if n == 0:
        return 0
    elif nguyen ==0:
        return dau + str(abs(n)) + "/" + str(abs(d))
    elif du == 0:
        return dau + str(nguyen)
    else:
        return dau + f"{nguyen},{du}/{abs(d)}"

def main():
    n1, d1 = map(int,input().split())
    n2, d2 = map(int,input().split())
    if n2 == 0 or d2 == 0 or d1 == 0:
        print("division by 0")
        return
    kq = caculate(n1,d1,n2,d2)
    for n,d in kq:
        print(mixed_num(n,d))
    

main()