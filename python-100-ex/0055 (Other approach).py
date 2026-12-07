a = list(map( int, input().split()))

# Approach 1: Create new list

max_2nd = []

for i in a:
    if i < max(a):
        max_2nd.append(i)
print( max(max_2nd))

# Approach 2: Max1 and max2

# Max1 = a [0]
# Max2 = None

# for i in a [1::]:
#     if i > Max1:
#         Max2 = Max1
#         Max1 = i
#     elif Max2 is None or i > Max2:
#         Max2 = i

# if Max2 is None:
#     print( "-")
# else:
#     print( Max2)


