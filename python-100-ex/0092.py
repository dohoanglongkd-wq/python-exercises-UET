def sum2(a, b):
    return a + b


def dvd2(a, b):
    return a / b


def main():
    a, b, c = map(int, input().split())

    if b == 0 or b + c == 0:
        print("Cannot devide 0")
        return

    sumtt = sum2(sum2(a, b), c)
    dvd = sum2(dvd2(a, b), c)
    dvdm = dvd2(a, sum2(b, c))
    print(f"{sumtt:.0f} {dvd:.2f} {dvdm:.3f}")

main()
