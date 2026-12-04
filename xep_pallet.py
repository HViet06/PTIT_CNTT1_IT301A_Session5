
"""Nghiệp vụ tính số cách xếp pallet lên dãy kệ Vinamilk."""

import timeit
from functools import lru_cache

CACHED_SAFE = 400


def ways_naive(n):
    """Tính số cách xếp bằng đệ quy trực tiếp, không ghi nhớ."""
    if n == 1:
        return 1

    if n == 2:
        return 2
    return ways_naive(n - 1) + ways_naive(n - 2)


def count_calls(n):
    """Đếm số lần gọi đệ quy, không sử dụng ways_naive."""
    if n == 1 or n == 2:
        return 1
    return 1 + count_calls(n - 1) + count_calls(n - 2)


@lru_cache(maxsize=None)
def ways_cached(n):
    """Tính số cách xếp bằng đệ quy có lru_cache."""
    if n == 1:
        return 1

    if n == 2:
        return 2
    return ways_cached(n - 1) + ways_cached(n - 2)


def ways_loop(n):
    """Tính số cách xếp bằng vòng lặp."""
    if n == 1:
        return 1

    if n == 2:
        return 2
    previous = 1
    current = 2
    for _ in range(3, n + 1):
        next_value = previous + current
        previous = current
        current = next_value

    return current


def ways(n):
    """Chọn phương pháp tính phù hợp với chiều dài dãy kệ."""
    if n <= CACHED_SAFE:
        return ways_cached(n), "lru_cache"

    return ways_loop(n), "vòng lặp"


def layouts(n):
    """Liệt kê tất cả cách xếp, ưu tiên pallet 1 mét trước."""
    if n == 1:
        return ["1"]

    if n == 2:
        return ["1+1", "2"]
    one_meter = [
        "1+" + layout
        for layout in layouts(n - 1)
    ]
    two_meter = [
        "2+" + layout
        for layout in layouts(n - 2)
    ]

    return one_meter + two_meter


def parse_length(text, high):
    """Kiểm tra chiều dài dãy kệ."""
    text = text.strip()

    if not text.isdigit() or not 1 <= int(text) <= high:
        raise ValueError(
            f"Chiều dài phải là số nguyên từ 1 đến {high} mét"
        )

    return int(text)


def benchmark(sizes, number=1):
    """Đo thời gian thực hiện của hai phương pháp bằng timeit."""
    results = []

    for n in sizes:
        naive_time = timeit.timeit(
            lambda: ways_naive(n),
            number=number
        ) * 1000
        ways_cached.cache_clear()

        cached_time = timeit.timeit(
            lambda: ways_cached(n),
            number=number
        ) * 1000
        results.append((n, naive_time, cached_time))
    return results
