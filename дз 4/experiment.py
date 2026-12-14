from threading import Thread
from time import perf_counter


def run_threads(start, stop, workers, process):
    # Правая граница каждого участка не входит в него.
    parts = [None] * workers
    threads = []

    def worker(i):
        left = start + (stop - start) * i // workers
        right = start + (stop - start) * (i + 1) // workers
        parts[i] = process(left, right)

    for i in range(workers):
        thread = Thread(target=worker, args=(i,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()
    return parts


def compare(sequential, parallel, workers=(1, 2, 4, 8)):
    start = perf_counter()
    answer = sequential()
    elapsed = perf_counter() - start
    print(f"Последовательно    {elapsed:.6f} с")

    for count in workers:
        start = perf_counter()
        result = parallel(count)
        elapsed = perf_counter() - start
        if result != answer:
            raise ValueError(f"Результаты различаются при числе потоков {count}")
        print(f"Потоков {count:2}         {elapsed:.6f} с   Результат совпал")
    return answer
