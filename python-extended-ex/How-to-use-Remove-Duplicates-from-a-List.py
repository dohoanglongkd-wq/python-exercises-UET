n = list(map(int, input().split()))
listt = []

for i in range (len(n)):
  if n[i] not in listt:
    listt.append(n[i])

print(listt)