import sys

a = list(map( int,sys. stdin.read().split()))
b = list(set( a))

b.sort()

if len(b) < 3:
    print( "-")
else:
    print( b[2])

# Aprroach 2:Sentinel - AI suggested
# a = []

# while True:
#     try:
#         i = int(input())
#         a.append(i)
#     except EOFError:
#         break

# a = list(set(a))
# a.sort()

# if len(a) < 3:
#     print("-")
# else:
#     print( a[2])

# Approach 3: Using for with sys.stdin - AI suggested

# a = []

# for line in sys.stdin:
#     x = int(line)
#     a.append(x)

# a = sorted(set(a))

# if len(a) < 3:
#     print("-")
# else:
#     print(a[2])


