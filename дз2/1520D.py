t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    count = {}
    answer = 0

    for i in range(n):
        value = a[i] - i

        if value in count:
            answer += count[value]
            count[value] += 1
        else:
            count[value] = 1

    print(answer)