n = int(input())

names = {}

for _ in range(n):
    s = input().strip()

    if s not in names:
        print("OK")
        names[s] = 1
    else:
        print(s + str(names[s]))
        names[s] += 1