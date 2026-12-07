#factorial la giai thua
def ftrl(n):
    gt = 1
    for i in range (2,n+1):
        gt *= i
    return gt

def comb (n, k):
    return ftrl(n) //(ftrl(k)*ftrl(n-k))

m = int(input())

def sum_comb (m):
    sum_cap = 0

    for i in range (m):
        n, k = map(int, input().split())
        sum_cap += comb(n, k)
    return sum_cap

print(sum_comb(m))