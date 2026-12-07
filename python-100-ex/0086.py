def nhap():
    a, b, c = map(int, input().split())
    return a,b,c

def cv (a,b,c):
    cv = a + b +c
    return cv

def dt (a,b,c):
    p = cv / 2
    dt = (p*(p-a)*(p-b)*(p-c))**0.5
    return dt

a, b, c = nhap()
cv = cv(a,b,c)
dt = dt(a,b,c)

print (f"{cv:.1f} {dt:.3f}")