a = list(map( int, input().split()))
negative = None

for i in a:
    if i < 0 and (negative is None or i > negative):
        negative = i
        
if negative is None:
    print( "-")
else:
    print( negative)