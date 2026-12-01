# Phân tích và thiết kế: phân loại độ phức tạp từ số đo

Ký hiệu: `m` = số lần đo của một báo cáo (độ dài list `measurements`); mỗi lần đo là một bộ `(n, so_buoc)`. `r` = trung bình cộng các tỉ lệ.

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Báo lỗi / trả về trong các bẫy |
|---|---|---|---|
| `check_measurements(measurements)` | `list[tuple[int, int \| float]]`: các bộ `(n, số bước)`, có thể không theo thứ tự | `list` **mới** gồm các bộ đã xếp theo `n` tăng dần. VD `[(4000, 7998000), (1000, 499500), (2000, 1999000)]` → `[(1000, 499500), (2000, 1999000), (4000, 7998000)]` | **Bẫy 1**: ít hơn 3 lần đo → `ValueError("Cần ít nhất 3 lần đo.")`. **Bẫy 2**: n = 1.000, 3.000, 9.000 → `ValueError("Các lần đo phải có n tăng gấp đôi.")`. **Bẫy 3**: có số bước ≤ 0 → `ValueError("Số bước phải lớn hơn 0.")`. **Bẫy 4**: trả về bản đã sắp xếp, list của người gọi giữ nguyên thứ tự |
| `growth_ratios(measurements)` | như trên | `list[float]` gồm m − 1 tỉ lệ `bước[i+1] / bước[i]` theo n tăng dần, làm tròn 2 chữ số. VD `tong_doanh_thu` → `[2.0, 2.0, 2.0]` | **Bẫy 1–3**: ném lại đúng `ValueError` của `check_measurements`. **Bẫy 4**: `don_trung` không theo thứ tự vẫn ra `[4.0, 4.0]`. **Bẫy 5**: `giam_dan` → `[0.67, 0.5]` |
| `classify(measurements)` | như trên | `str`, một trong `"O(1)"`, `"O(log n)"`, `"O(n)"`, `"O(n log n)"`, `"O(n^2)"`. VD `xep_hang` → `"O(n log n)"` | **Bẫy 1–3**: `ValueError` như trên. **Bẫy 4**: phân loại đúng (`don_trung` → `"O(n^2)"`). **Bẫy 5**: số bước giảm (`[0.67, 0.5]`, quy tắc 2) hoặc tăng gấp 8 mỗi lần (r = 8 ≥ 5, quy tắc 7) → `"Không xác định"` |
| `report_line(name, measurements)` | `name: str`, `measurements` như trên | `str`: `"{name}: {lớp} (tỉ lệ trung bình {r:.2f})"`. VD `"tong_doanh_thu: O(n) (tỉ lệ trung bình 2.00)"` | **Bẫy 1–3**: **không ném lỗi** mà trả `"{name}: số đo không hợp lệ - {thông báo}"`, VD `"thieu_so_do: số đo không hợp lệ - Cần ít nhất 3 lần đo."`. **Bẫy 5**: `"giam_dan: Không xác định (tỉ lệ trung bình 0.58)"` |

Thứ tự kiểm tra trong `check_measurements`: số lần đo → số bước > 0 → n gấp đôi (sau khi sắp xếp). Một n ≤ 0 cũng bị coi là "không tăng gấp đôi" (vì 0 × 2 = 0).

## 2. Tỉ lệ của từng lớp khi n tăng gấp đôi; vì sao các ngưỡng tách được các lớp

Số bước ước lượng (log cơ số 2, log₂1.000 ≈ 10, log₂2.000 ≈ 11):

| Lớp | Số bước n = 1.000 | n = 2.000 | Tỉ lệ |
|---|---|---|---|
| O(1) | 1 | 1 | 1,00 |
| O(log n) | ≈ 10 | ≈ 11 | ≈ 1,10 |
| O(n) | 1.000 | 2.000 | 2,00 |
| O(n log n) | ≈ 10.000 | ≈ 22.000 | ≈ 2,20 |
| O(n²) | 1.000.000 | 4.000.000 | 4,00 |

Tổng quát khi n → 2n: O(1) giữ nguyên tỉ lệ 1; O(log n) có tỉ lệ (log n + 1) / log n = 1 + 1/log₂n, chỉ nhỉnh hơn 1; O(n) có tỉ lệ đúng 2; O(n log n) có tỉ lệ 2·(1 + 1/log₂n), hơi trên 2; O(n²) có tỉ lệ 4; O(n³) có tỉ lệ 8; O(2ⁿ) tăng còn nhanh hơn nhiều.

Vì sao các ngưỡng tách được các lớp: mỗi ngưỡng nằm **giữa** tỉ lệ đặc trưng của hai lớp liền kề, nên sai số đo vừa phải vẫn không đẩy một lớp sang lớp bên cạnh.

- **O(1)**: tỉ lệ đúng bằng 1, được bắt riêng bằng quy tắc 1 (mọi số bước bằng nhau) trước khi xét r.
- **1,5** nằm giữa O(log n) (~1,1) và O(n) (2). Khoảng cách tới cả hai bên đều rộng.
- **2,15** nằm giữa O(n) (2,00) và O(n log n) (2,2 ở n = 1.000; 2,18 ở n = 2.000; 2,17 ở n = 4.000). Đây là ngưỡng **hẹp nhất**, vì tỉ lệ của n log n càng tiến về 2 khi n lớn. Ví dụ `xep_hang` có r = 2,18, chỉ hơn ngưỡng 0,03.
- **3** nằm giữa O(n log n) (~2,2) và O(n²) (4).
- **5** nằm trên O(n²) (4) với biên độ 1. Tỉ lệ ≥ 5, như O(n³) = 8 hay hàm mũ, không thuộc lớp nào trong bảng nên rơi vào quy tắc 7 "Không xác định" thay vì bị xếp nhầm là n².
- **Tỉ lệ < 1** (quy tắc 2): số bước giảm khi dữ liệu tăng không ứng với lớp nào, thường là do đo nhầm. Quy tắc này phải đứng **trước** quy tắc 3, nếu không `giam_dan` (r = 0,58 < 1,5) sẽ bị xếp nhầm là O(log n).

## 3. Vì sao check_measurements trả về bản sao

- **List thuộc về người gọi.** Bảng số đo gốc còn được dùng tiếp, ví dụ để in, lưu hoặc so sánh, và thứ tự nhập có thể mang ý nghĩa (thứ tự chạy thực tế). Một hàm "kiểm tra" mà âm thầm đổi thứ tự dữ liệu là tác dụng phụ bất ngờ. Kịch bản chạy thử còn yêu cầu rõ `reports["don_trung"][0]` vẫn là `(4000, 7998000)` sau khi gọi.
- **Nếu dùng `measurements.sort()`**, sau `growth_ratios(reports["don_trung"])` list của người gọi đã bị đổi thành `[(1000, …), …]`, và dòng "giữ nguyên thứ tự" sẽ in sai.
- **Đầu vào có thể không sửa được**, ví dụ một tuple các bộ số đo. `sorted()` chạy được với mọi iterable, còn `.sort()` chỉ có trên list.
- **Chi phí rất nhỏ:** bản sao chỉ có m phần tử (m thường là 3–5), O(m) bộ nhớ, không đáng kể so với độ an toàn có được.

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `check_measurements` | O(m log m): `sorted` O(m log m) + hai lượt duyệt O(m) | O(m): list bản sao |
| `growth_ratios` | O(m log m): gọi `check_measurements` + một lượt O(m) | O(m): bản sao + list m − 1 tỉ lệ |
| `classify` | O(m log m): kiểm tra + tỉ lệ + một lượt O(m) qua bảng quy tắc (bảng có số dòng cố định nên là O(1)) | O(m) |
| `report_line` | O(m log m): như `classify` + định dạng chuỗi O(1) | O(m) |

`classify` và `report_line` gọi `check_measurements` rồi `growth_ratios`, nên việc kiểm tra và sắp xếp chạy hai lần. Hằng số nhân 2 không làm đổi Big-O, và code kiểm tra vẫn chỉ viết ở một chỗ. Với m ≈ 4 lần đo, mọi hàm gần như tức thời; đây không phải phần cần tối ưu.

## Nghiên cứu mở rộng

### timeit và time.perf_counter

- **`time.perf_counter()`** là một **đồng hồ**: trả về số giây (kiểu float) với độ phân giải cao nhất có thể, dùng để đo khoảng thời gian ngắn. Giá trị đơn lẻ của nó không có ý nghĩa (mốc 0 không xác định); chỉ **hiệu của hai lần gọi** mới có nghĩa. Nó đo thời gian thực trôi qua, gồm cả lúc tiến trình ngủ hoặc bị hệ điều hành tạm dừng để chạy việc khác. Trên CPython, nó không bao giờ chạy lùi (dùng chung đồng hồ với `time.monotonic()`), khác với `time.time()` có thể nhảy lùi khi đồng hồ hệ thống bị chỉnh. Muốn đo bằng nó, mình tự viết `start = perf_counter(); f(); end = perf_counter()`, nên dễ đo sai (một lần duy nhất, gồm cả nhiễu).
- **`timeit`** là một **công cụ đo** được xây dựng trên `perf_counter` (đây là bộ đếm mặc định của nó). Nó tự lo những chi tiết dễ làm sai: chạy đoạn mã `number` lần liên tiếp để tổng thời gian đủ lớn so với độ phân giải đồng hồ; với `repeat`, lặp cả quá trình nhiều vòng và trả về danh sách kết quả; mặc định **tắt bộ thu gom rác (GC)** trong lúc đo để các lần đo dễ so sánh với nhau hơn. Bản dòng lệnh (`python -m timeit`) còn tự chọn số lần lặp cho đủ khoảng 0,2 giây.
- **Vì sao lặp nhiều lần và lấy nhỏ nhất:** thời gian đo được = thời gian thật của đoạn mã + nhiễu (hệ điều hành chuyển sang tiến trình khác, CPU đổi xung nhịp, bộ nhớ đệm còn nguội, GC…). Nhiễu **chỉ cộng thêm**, không bao giờ làm đoạn mã chạy nhanh hơn khả năng thật của máy. Vì vậy giá trị nhỏ nhất là lần "ít bị làm phiền nhất", gần với chi phí thật nhất. Tài liệu Python cũng khuyên chủ yếu nhìn vào `min()`, coi trung bình và độ lệch chuẩn là ít hữu ích ở đây. Chạy `number` lần trong một vòng thì giúp các hàm rất nhanh (vài micro giây) không bị chìm dưới độ phân giải đồng hồ và chi phí gọi đồng hồ.

### Kết quả đo (`python nghien_cuu.py`)

Hai hàm tự viết trên list `range(n)`: `total_amount` là O(n) (cộng tổng, một vòng lặp), `count_equal_pairs` là O(n²) (so mọi cặp i < j). Thời gian tính bằng **mili giây**, đo bằng `timeit.repeat(repeat=7)` rồi lấy min (O(n): `number=200`; O(n²): `number=1`):

| Hàm | n = 1.000 | 2.000 | 4.000 | 8.000 | tỉ lệ | classify |
|---|---|---|---|---|---|---|
| O(n) `total_amount` | 0,0142 | 0,0286 | 0,0575 | 0,1165 | [2.01, 2.01, 2.03] | **O(n)** ✔ |
| O(n²) `count_equal_pairs` | 9,879 | 41,706 | 169,308 | 646,077 | [4.22, 4.06, 3.82] | **O(n^2)** ✔ |

Chạy lại 3 lần bằng `timeit` đều phân loại đúng, dù tỉ lệ dao động: O(n) từ 1,87 đến 2,05; O(n²) từ 3,82 đến 4,22.

Khi **chỉ đo một lần** bằng `perf_counter` (không lặp, không lấy min), O(n) vẫn ra đúng trong 5 lần chạy nhưng tỉ lệ đã lệch nhiều hơn: có lần là `[1.41, 2.01, 2.08]`, có lần là `[1.83, 1.99, 2.25]`. Tỉ lệ 2,25 đã vượt ngưỡng 2,15; nếu cả ba tỉ lệ cùng lệch như vậy thì O(n) sẽ bị xếp nhầm thành O(n log n).

Với **n rất nhỏ** (10, 20, 40, 80), đo một lần bằng `perf_counter`, kết quả **sai hẳn**: lần chạy đầu cho `[1.14, 0.42, 0.84, 1.25]` µs, tỉ lệ `[0.37, 2.0, 1.48]` → **"Không xác định"**. Lần gọi đầu tiên chậm vì bộ nhớ đệm còn nguội, nên "số bước giảm" khi n tăng. Các lần sau ra tỉ lệ đầu là 1,0 vì chi phí cố định của lời gọi hàm lấn át phần việc tỉ lệ với n.

Đối chứng bằng **số bước** (đếm, không đo giờ): O(n) luôn ra `[2.0, 2.0, 2.0]`, O(n²) luôn ra `[4.0, 4.0, 4.0]`, và lần chạy nào cũng như nhau.

Phiên bản Python và máy đo: **Python 3.13.18**, Linux (kernel 6.18, x86_64), CPU Intel Xeon @ 2.30GHz, 2 nhân, máy ảo đám mây dùng chung tài nguyên.

### Kết quả có luôn đúng lớp không? Vì sao phân loại bằng thời gian kém ổn định

**Không luôn đúng.** Với n đủ lớn và đo cẩn thận bằng `timeit` (lặp, lấy min) thì kết quả trong thí nghiệm đều đúng. Nhưng chỉ cần đo một lần, hoặc n nhỏ, là có thể lệch sang lớp khác hoặc thành "Không xác định". Nguyên nhân:

1. **Số bước là con số xác định, thời gian thì không.** Cùng một hàm, cùng một n luôn cho đúng một số bước. Thời gian thì phụ thuộc trạng thái máy ở thời điểm đo: tiến trình khác chiếm CPU, CPU tăng hoặc giảm xung nhịp (turbo, tiết kiệm điện), máy ảo dùng chung phần cứng, GC chạy xen vào. Nhiễu này ngẫu nhiên nên mỗi lần chạy ra tỉ lệ khác nhau.
2. **Chi phí cố định không tỉ lệ với n.** Thời gian thật ≈ a·f(n) + b, trong đó b là chi phí gọi hàm, gọi đồng hồ, cấp phát… Khi n nhỏ, b chiếm phần lớn nên tỉ lệ bị kéo về 1. Đó là lý do O(n) với n = 10…80 cho tỉ lệ ~1,0, dễ bị xếp nhầm thành O(log n). Đếm số bước thì không có thành phần b này.
3. **Phần cứng không "phẳng".** Khi dữ liệu vượt dung lượng bộ nhớ đệm (cache L1/L2/L3), mỗi bước đột ngột tốn nhiều thời gian hơn, làm tỉ lệ tăng vọt ở một mốc n. Lần chạy đầu tiên lại chậm hơn vì cache còn nguội. Mô hình "mỗi bước tốn thời gian như nhau" của Big-O không còn đúng hoàn toàn.
4. **Ngưỡng 2,15 rất hẹp.** O(n) (2,00) và O(n log n) (~2,2) chỉ cách nhau khoảng 0,2, nên sai số 5–10% của phép đo thời gian là đủ làm đổi lớp. Với số bước thì không có sai số.
5. **Nhiễu nhân lên qua phép chia.** Mỗi tỉ lệ là thương của hai lần đo đều có nhiễu, nên sai số của tỉ lệ có thể lớn hơn sai số của từng lần đo.

Kết luận: số bước phù hợp để **phân loại** (ổn định, lặp lại được), còn thời gian phù hợp để **kiểm chứng trên máy thật**. Nếu buộc phải dùng thời gian thì nên dùng `timeit` lặp nhiều lần lấy min, chọn n đủ lớn, đo trên máy rảnh, và chạy nhiều lần để xem kết quả có giữ nguyên lớp không.

### Nguồn đã đọc

1. Tài liệu Python, mô-đun `timeit`: https://docs.python.org/3/library/timeit.html. Mình đọc về bộ đếm mặc định là `perf_counter`, việc tắt GC khi đo, và lời khuyên dùng `min()` của `repeat()`.
2. Tài liệu Python, mô-đun `time`, mục `time.perf_counter`: https://docs.python.org/3/library/time.html#time.perf_counter. Mình đọc về độ phân giải cao, mốc không xác định, tính không chạy lùi trên CPython, và so sánh với `time.time()` và `time.process_time()`.
3. Bài đọc Lesson 02 (số bước ước lượng của các lớp độ phức tạp) và Lesson 03 mục 3.3 (đo thời gian bằng `timeit`) của môn IT301.
4. Có hỏi AI (Claude) để tóm tắt hai trang tài liệu trên và gợi ý nguyên nhân gây nhiễu khi đo thời gian. Mình đã kiểm chứng lại bằng thí nghiệm trong `nghien_cuu.py` và viết lại bằng lời của mình.
