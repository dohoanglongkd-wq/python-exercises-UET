def min2(a,b):
    if a<b:
        return a
    else:
        return b

def main():
    a,b,c = map(int,input().split())

    minab = min2(a,b)
    minabc = min2(minab, c)

    print(minabc)
main()