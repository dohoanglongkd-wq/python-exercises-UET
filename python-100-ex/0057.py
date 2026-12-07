import sys

a = list(map( float,sys. stdin.read().split()))
b = set()

for i in a:
    if i == int(i):
        b.add(i)

print(len( b))

# Approach 2: Not using set
# b = []

# for i in a:
#     if i == int(i):
#         if int(i) not in b:
#             b.append(i)

# print( len(b))