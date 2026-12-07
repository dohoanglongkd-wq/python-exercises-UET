import sys

n = int(input())
nnumbers = list(map( int,sys.stdin.read().split()))

if n != len(nnumbers):
    print( "Nhap du so luong phan tu hoac dung so luong so nguyen duong n")
else:
#     dau_ra = []

#     for i in nnumbers:
#         if i not in dau_ra:
#             count = 0

#             for j in nnumbers:
#                 if j == i:
#                     count += 1

#             print(i, count)
#             dau_ra.append(i)

# Approach 2: Using set()
    dau_ra = set()

    for i in nnumbers:
        if i not in dau_ra:
            count = nnumbers.count(i)
            print( i, count)
            dau_ra.add(i)

# Approach 3: Using dict - AI suggested=

data = list(map( int,sys. stdin.read().split()))
n = data[0]
nnumbers = data[1:n + 1]

dau_ra = {}

for x in nnumbers:
    dau_ra[x] = dau_ra.get( x, 0) + 1

for x, count in dau_ra.items():
    print( x,count)

# Approach 4: Def
def count_frequency(nnumbers):
    dau_ra= {}

    for x in nnumbers:
        dau_ra[x] = dau_ra.get(x,0) + 1

    return dau_ra

n = data[0]
nnumbers = data[1:n + 1]

ket_qua = count_frequency(nnumbers)

for x, count in ket_qua.items():
    print(x, count)