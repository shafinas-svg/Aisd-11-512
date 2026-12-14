def main():
    n, time_limit = map(int, input().split())
    books = list(map(int, input().split()))
    left = 0
    minutes = 0
    best = 0

    for right in range(n):
        minutes += books[right]
        # Пока времени не хватает, убираем первую книгу окна.
        while minutes > time_limit:
            minutes -= books[left]
            left += 1
        best = max(best, right - left + 1)

    print(best)


if __name__ == "__main__":
    main()
