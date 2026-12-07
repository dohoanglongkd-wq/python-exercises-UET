def gcf():
    a, b = map(int,input().split())
    m, n = a, b

    while b != 0:
        a, b = b , a%b #AI explain: Euclid algorithm
    return f"{int(m//a)}/{int(n//a)}"

print(gcf())
