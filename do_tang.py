"""Phân loại độ phức tạp của báo cáo từ các lần đo số bước, cho nhóm hiệu năng của Shopee."""


MIN_MEASUREMENTS = 3
UNKNOWN = "Không xác định"

# Bảng quy tắc 3 -> 6 của mục 2.3: (ngưỡng trên của r, lớp). Duyệt theo thứ tự, gặp dòng đúng thì dừng.
RATIO_RULES = [
    (1.5, "O(log n)"),
    (2.15, "O(n)"),
    (3, "O(n log n)"),
    (5, "O(n^2)"),
]


def check_measurements(measurements):
    """Trả về bản sao các lần đo đã xếp theo n tăng dần; báo ValueError nếu số đo không hợp lệ (xem đề, mục 2.1).

    Thời gian O(m log m) do sắp xếp; bộ nhớ phụ O(m) cho bản sao.
    """
    if len(measurements) < MIN_MEASUREMENTS:
        raise ValueError("Cần ít nhất 3 lần đo.")

    # sorted() tạo list MỚI theo n tăng dần; list của người gọi giữ nguyên thứ tự (bẫy 4).
    ordered = sorted(measurements, key=lambda measurement: measurement[0])

    for _, steps in ordered:
        if steps <= 0:                          # tránh chia cho 0 khi tính tỉ lệ (bẫy 3)
            raise ValueError("Số bước phải lớn hơn 0.")

    if ordered[0][0] <= 0:                      # n = 0 thì "gấp đôi" vẫn là 0, không phải n tăng
        raise ValueError("Các lần đo phải có n tăng gấp đôi.")
    for index in range(len(ordered) - 1):       # O(m): mỗi n phải đúng bằng 2 lần n trước (bẫy 2)
        if ordered[index + 1][0] != 2 * ordered[index][0]:
            raise ValueError("Các lần đo phải có n tăng gấp đôi.")

    return ordered


def growth_ratios(measurements):
    """Trả về list tỉ lệ số bước giữa hai lần đo liên tiếp, làm tròn 2 chữ số (xem đề, mục 2.2).

    Thời gian O(m log m) (do check_measurements); bộ nhớ phụ O(m).
    """
    ordered = check_measurements(measurements)
    return [
        round(ordered[index + 1][1] / ordered[index][1], 2)
        for index in range(len(ordered) - 1)
    ]


def _average_ratio(measurements):
    """Trả về (tỉ lệ các lần đo, r = trung bình cộng các tỉ lệ); dùng chung cho classify và report_line."""
    ratios = growth_ratios(measurements)
    return ratios, sum(ratios) / len(ratios)


def _classify_from(ordered, ratios, average):
    """Áp dụng bảng quy tắc mục 2.3 từ trên xuống, gặp dòng đúng thì dừng. O(m)."""
    first_steps = ordered[0][1]
    if all(steps == first_steps for _, steps in ordered):   # quy tắc 1
        return "O(1)"
    if any(ratio < 1 for ratio in ratios):                   # quy tắc 2: số bước giảm (bẫy 5)
        return UNKNOWN
    for upper_bound, label in RATIO_RULES:                   # quy tắc 3 -> 6
        if average < upper_bound:
            return label
    return UNKNOWN                                           # quy tắc 7: tăng quá nhanh (bẫy 5)


def classify(measurements):
    """Trả về lớp độ phức tạp theo bảng quy tắc ở mục 2.3 của đề.

    Thời gian O(m log m); bộ nhớ phụ O(m).
    """
    ordered = check_measurements(measurements)
    ratios, average = _average_ratio(ordered)
    return _classify_from(ordered, ratios, average)


def report_line(name, measurements):
    """Trả về một dòng của bảng hiệu năng (xem đề, mục 2.4).

    Thời gian O(m log m); bộ nhớ phụ O(m).
    """
    try:
        ordered = check_measurements(measurements)
    except ValueError as error:
        return f"{name}: số đo không hợp lệ - {error}"
    ratios, average = _average_ratio(ordered)
    label = _classify_from(ordered, ratios, average)
    return f"{name}: {label} (tỉ lệ trung bình {average:.2f})"


if __name__ == "__main__":
    reports = {
        "in_tieu_de": [(1000, 4), (2000, 4), (4000, 4), (8000, 4)],
        "tim_don": [(1000, 10), (2000, 11), (4000, 12), (8000, 13)],
        "tong_doanh_thu": [(1000, 1002), (2000, 2002), (4000, 4002), (8000, 8002)],
        "xep_hang": [(1000, 9976), (2000, 21952), (4000, 47904), (8000, 103808)],
        "don_trung": [(4000, 7998000), (1000, 499500), (2000, 1999000)],
        "do_nham": [(1000, 500), (3000, 1500), (9000, 4500)],
        "thieu_so_do": [(1000, 10), (2000, 20)],
        "giam_dan": [(1000, 90), (2000, 60), (4000, 30)],
    }
    for name, data in reports.items():
        print(report_line(name, data))
    print("Tỉ lệ của don_trung:", growth_ratios(reports["don_trung"]))
    print("Số đo don_trung giữ nguyên thứ tự:", reports["don_trung"][0])
