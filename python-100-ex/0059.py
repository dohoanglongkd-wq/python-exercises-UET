import sys

n= int(input())
nnumbers = list(map( int, sys.stdin. read().split()))

def count_frequency(nnumbers):
    dau_ra= {}

    for x in nnumbers:
        dau_ra[x] = dau_ra.get(x,0) + 1

    return dau_ra

if n != len(nnumbers):
    print("Nhap du so luong phan tu hoac nhap dung tong so phan tu!")
else:
    n = nnumbers[0]
    nnumbers = nnumbers[1:n + 1]

ket_qua = count_frequency(nnumbers)

for j 