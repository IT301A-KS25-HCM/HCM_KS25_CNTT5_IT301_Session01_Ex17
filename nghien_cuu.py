"""Nghiên cứu mở rộng: phân loại độ phức tạp bằng THỜI GIAN đo được thay cho số bước.

Chạy: python nghien_cuu.py
Đo hai hàm tự viết (một O(n), một O(n^2)) với n = 1.000, 2.000, 4.000, 8.000 rồi đưa vào classify.
"""
import platform
import time
import timeit

from do_tang import classify, growth_ratios

SIZES = [1000, 2000, 4000, 8000]


def total_amount(orders):
    """O(n): cộng tổng tiền, mỗi đơn duyệt đúng một lần."""
    total = 0
    for amount in orders:
        total += amount
    return total


def count_equal_pairs(orders):
    """O(n^2): đếm số cặp đơn có cùng số tiền bằng cách so mọi cặp (i, j), i < j."""
    count = 0
    n = len(orders)
    for i in range(n):
        for j in range(i + 1, n):
            if orders[i] == orders[j]:
                count += 1
    return count


def measure_timeit(func, repeat, number, sizes=SIZES):
    """Đo bằng timeit: chạy number lần mỗi vòng, lặp repeat vòng, lấy vòng NHỎ NHẤT rồi chia cho number."""
    measurements = []
    for n in sizes:
        orders = list(range(n))
        best = min(timeit.repeat(lambda: func(orders), repeat=repeat, number=number)) / number
        measurements.append((n, best))
    return measurements


def measure_once(func, sizes=SIZES):
    """Đo "ngây thơ": mỗi n chỉ chạy MỘT lần bằng time.perf_counter, không lặp, không lấy min."""
    measurements = []
    for n in sizes:
        orders = list(range(n))
        start = time.perf_counter()
        func(orders)
        measurements.append((n, time.perf_counter() - start))
    return measurements


def show(title, measurements, unit="ms", scale=1000):
    values = " | ".join(f"{value * scale:.4f}" for _, value in measurements)
    print(f"{title:<34} {unit}: {values} | tỉ lệ {growth_ratios(measurements)} -> {classify(measurements)}")


if __name__ == "__main__":
    print(f"Python {platform.python_version()} trên {platform.platform()}, bộ xử lý: {platform.processor() or platform.machine()}")
    print()
    print("A. timeit, lặp nhiều lần và lấy nhỏ nhất (repeat=7)")
    for run in range(1, 4):
        show(f"  O(n)   total_amount, lần {run}", measure_timeit(total_amount, repeat=7, number=200))
        show(f"  O(n^2) count_equal_pairs, lần {run}", measure_timeit(count_equal_pairs, repeat=7, number=1))
    print()
    print("B. perf_counter, mỗi n chỉ đo một lần")
    for run in range(1, 6):
        show(f"  O(n)   total_amount, lần {run}", measure_once(total_amount))
    for run in range(1, 3):
        show(f"  O(n^2) count_equal_pairs, lần {run}", measure_once(count_equal_pairs))
    print()
    print("C. n rất nhỏ (10, 20, 40, 80): chi phí cố định của lời gọi hàm lấn át phần tăng theo n")
    small = [10, 20, 40, 80]
    for run in range(1, 4):
        show(f"  O(n)   total_amount, lần {run}", measure_once(total_amount, small), "µs", 1_000_000)
    show("  O(n)   total_amount, timeit", measure_timeit(total_amount, 7, 2000, small), "µs", 1_000_000)
    print()
    print("D. Số BƯỚC (đếm, không đo giờ) để so sánh: luôn cho cùng một kết quả")
    show("  O(n)   số bước = n", [(n, n) for n in SIZES], "bước", 1)
    show("  O(n^2) số bước = n(n-1)/2", [(n, n * (n - 1) // 2) for n in SIZES], "bước", 1)
