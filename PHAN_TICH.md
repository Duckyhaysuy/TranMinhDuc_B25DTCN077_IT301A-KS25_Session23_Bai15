 1. Bộ dữ liệu thử

Kết quả đúng ở cột thứ hai được xác định trước khi chạy mã AI. Mã trong kết quả đúng đã được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. "Chung" là số mã duy nhất có trong cả hai danh sách.

| STT | Dữ liệu `(first, second)` | Kết quả đúng dự đoán `(gộp, chung)` | Mã AI `(gộp, chung)` | Sau khi sửa `(gộp, chung)` |
|---|---|---|---|---|
| 1 | `(["KH01", "KH02"], ["KH02", "KH03"])` | `(["KH01", "KH02", "KH03"], 1)` | `(["KH01", "KH02", "KH03"], 1)` | `(["KH01", "KH02", "KH03"], 1)` |
| 2 | `([" kh11 "], ["KH11"])` | `(["KH11"], 1)` | `([" kh11 ", "KH11"], 0)` | `(["KH11"], 1)` |
| 3 | `(["KH1", "KH1"], ["KH1"])` | `(["KH1"], 1)` | `(["KH1"], 2)` | `(["KH1"], 1)` |
| 4 | `(["KH2", "KH2"], ["KH3"])` | `(["KH2", "KH3"], 0)` | `(["KH2", "KH3"], 0)` | `(["KH2", "KH3"], 0)` |
| 5 | `(["KH4"], ["KH4", "KH4"])` | `(["KH4"], 1)` | `(["KH4"], 1)` | `(["KH4"], 1)` |
| 6 | `(["kh7", " KH7 "], ["KH7"])` | `(["KH7"], 1)` | `(["kh7", " KH7 ", "KH7"], 0)` | `(["KH7"], 1)` |
| 7 | `([], [])` | `([], 0)` | `([], 0)` | `([], 0)` |
| 8 | `(["KH08", "KH03", "KH08"], ["KH03", "KH10", "KH08", "KH12"])` | `(["KH08", "KH03", "KH10", "KH12"], 2)` | `(["KH08", "KH03", "KH10", "KH12"], 3)` | `(["KH08", "KH03", "KH10", "KH12"], 2)` |

Ca 2 và 6 làm lộ việc không chuẩn hóa. Ca 3 và 8 làm lộ việc đếm lặp ở danh sách thứ nhất; ca 5 cho thấy chỉ lặp ở danh sách thứ hai thì lỗi đếm đó chưa xuất hiện. Ca 4 kiểm tra rằng mã lặp nhưng không chung vẫn chỉ có một dòng trong danh sách gộp. Ca 1 và 7 là các trường hợp cơ bản/biên.

 2. Phân tích từng lỗi

### Lỗi 1 — Không chuẩn hóa mã khách

- **Dòng lệnh gây lỗi:** `if code not in result` trong `merge_guests`; `if code in second` trong `count_shared`. Hai phép so sánh dùng nguyên văn chuỗi đầu vào.
- **Nguyên nhân:** khoảng trắng đầu/cuối và chữ hoa/thường không được loại bỏ/chuẩn hóa trước khi so sánh. Vì vậy cùng một khách có thể bị giữ thành hai mã trong kết quả gộp và bị bỏ sót khi đếm chung.
- **Dữ liệu ngắn nhất làm lộ:** `first = [" a "]`, `second = ["A"]`. Đúng phải là gộp `["A"]`, chung `1`; mã AI trả gộp `[" a ", "A"]`, chung `0`.
- **Sửa:** dùng `_normalize_code(code) = code.strip().upper()` ở cả hai hàm; chỉ đưa mã đã chuẩn hóa vào kết quả và cấu trúc ghi nhớ.

### Lỗi 2 — Đếm một khách nhiều lần

- **Dòng lệnh gây lỗi:** trong `count_shared`, vòng lặp `for code in first` cộng `count += 1` mỗi khi `code in second`.
- **Nguyên nhân:** vòng lặp đi qua từng dòng của `first`, không phải từng khách duy nhất. Một mã lặp ở `first` được tính lại dù chỉ là một khách. Lặp chỉ ở `second` không gây lỗi này do `in` chỉ trả lời có/không.
- **Dữ liệu ngắn nhất làm lộ:** `first = ["X", "X"]`, `second = ["X"]`. Đúng là `1`, AI trả `2`.
- **Sửa:** tạo tập mã chuẩn hóa cho mỗi danh sách rồi lấy độ dài giao của hai tập. Mỗi mã chung chỉ xuất hiện một lần trong giao.

### Lỗi 3 — Tra cứu tuyến tính làm gộp thành bậc hai

- **Dòng lệnh gây lỗi:** `if code not in result` trong `merge_guests`.
- **Nguyên nhân:** `result` là `list`; `in` phải lần lượt so sánh với các phần tử đến khi thấy mã hoặc hết danh sách, nên chi phí là O(m), không phải O(1). Với 2n mã phân biệt, danh sách kết quả dài dần; tổng số phép so sánh tăng theo O(n²). `first + second` còn tạo thêm một danh sách tạm.
- **Dữ liệu làm lộ:** với hai danh sách không giao nhau, mỗi danh sách gồm n mã khác nhau. Mã AI tốn 146.242 ms ở n=2.000 và 1,872.873 ms ở n=8.000. Khi n tăng gấp đôi, thời gian tăng 3,16x rồi 4,05x, phù hợp với xu hướng bậc hai hơn là tuyến tính.
- **Sửa:** dùng `set` `seen` để kiểm tra mã đã gặp với thời gian trung bình O(1); duyệt riêng từng đầu vào đúng một lượt, không ghép hai list thành list tạm. Thời gian gộp trung bình O(n), bộ nhớ phụ O(n).

### Số đo `timeit`

Môi trường đo: Python 3.15.2, Windows 11 (10.0.26300), Intel64 Family 6 Model 165 Stepping 2. Mỗi danh sách có n mã chuỗi duy nhất; hai danh sách rời nhau. Số ở các hàng đến 8.000 là trung vị của ba lần `timeit` chạy một lần mỗi lần. Mã AI được đo bằng đúng thuật toán ban đầu trong đề; bản sửa đo trực tiếp từ `gop_khach_ai.py`. Đơn vị là mili giây.

| Số mã mỗi danh sách (n) | Mã AI `merge` (ms) | Tỉ lệ AI so với hàng trên | Sau sửa `merge` (ms) | Tỉ lệ sau sửa so với hàng trên | Sau sửa `count_shared` (ms) |
|---:|---:|---:|---:|---:|---:|
| 2.000 | 146.242 | — | 0.627 | — | 0.600 |
| 4.000 | 461.886 | 3.16x | 1.495 | 2.39x | 0.982 |
| 8.000 | 1,872.873 | 4.05x | 2.842 | 1.90x | 2.810 |
| 60.000 | khoảng 105,349 (ước lượng) | — | 40.110 (đo) | — | 22.849 (đo) |

Ước lượng AI tại 60.000 được ngoại suy từ số đo 8.000 theo O(n²): `1,872.873 ms × (60,000 / 8,000)² ≈ 105,349 ms`, tức khoảng 105 giây. Đây là ước lượng, không phải số đo trực tiếp. Bản sửa ở 60.000 được đo trực tiếp bằng `timeit` (trung vị ba lần). Các tỉ lệ của bản sửa gần 2 khi n gấp đôi, phù hợp xu hướng O(n) trung bình; thời gian thực tế có thể dao động theo máy/tải hệ thống.

 3. Đánh giá lời giải thích của AI

1. **"`in` của Python được tối ưu sẵn nên tra rất nhanh." — Sai trong ngữ cảnh này.** `in` trên `list` vẫn cần tìm tuần tự, O(m); `in` trên `set` mới có thời gian trung bình O(1). Tối ưu triển khai không đổi độ phức tạp của cấu trúc dữ liệu.
2. **"Mỗi hàm chỉ có một vòng lặp, vì vậy độ phức tạp là O(n)." — Sai.** `merge_guests` tìm kiếm ẩn bên trong `code not in result`, cho thời gian O(n²) với dữ liệu phân biệt. `count_shared` có vòng lặp tìm kiếm ẩn ở `code in second`, cho O(n × m), và còn đếm trùng nếu `first` lặp mã.
3. **"Mã luôn đúng định dạng, không cần xử lý thêm." — Không phù hợp yêu cầu đầu vào.** Đề nêu rõ mã được chép từ Excel, có thể có khoảng trắng và khác kiểu chữ. Phải chuẩn hóa trước khi so sánh, gộp và đếm.

Ba test gốc đều xanh vì dữ liệu dùng mã in hoa, đã sạch; test đếm khách chung không lặp mã trong `first`; các test chỉ dùng danh sách rỗng hoặc dữ liệu nhỏ nên không thể hiện chi phí bậc hai. Test gộp cơ bản có lặp chính xác `"KH07"` nên chỉ chứng minh được việc bỏ trùng nguyên văn, không bao phủ biến thể khác chữ/space.

 4. Nhật ký giữ – sửa – loại bỏ

| Phần mã | Giữ / Sửa / Bỏ | Lý do |
|---|---|---|
| Tên và tham số `merge_guests(first, second)`, `count_shared(first, second)` | Giữ | Giữ nguyên API như yêu cầu. |
| `summary` và chuỗi định dạng | Giữ | Chuỗi hiển thị không sai; summary tiếp tục sử dụng kết quả hai hàm đã sửa. |
| Thứ tự duyệt danh sách thứ nhất rồi danh sách thứ hai | Giữ | Đảm bảo thứ tự xuất hiện đầu tiên và ưu tiên đại lý thứ nhất. |
| So sánh mã thô, chưa chuẩn hóa | Sửa | Chuẩn hóa `.strip().upper()` trước khi ghi nhớ/so sánh. |
| Kiểm tra trùng bằng `code not in result` | Bỏ | List membership tuyến tính; thay bằng set `seen` tra cứu trung bình O(1). |
| `first + second` | Bỏ | Không cần tạo list tạm; lặp qua hai danh sách theo đúng thứ tự. |
| Đếm `count += 1` trên mỗi phần tử `first` | Bỏ | Đếm lặp khách; thay bằng giao hai tập mã đã chuẩn hóa và duy nhất. |
| Hai list đầu vào | Giữ nguyên | Không sửa trực tiếp dữ liệu do bên gọi cung cấp. |

 5. Kiểm chứng sau khi sửa

- Chạy lại cả 8 bộ dữ liệu ở mục 1: mọi kết quả sau sửa khớp với dự đoán.
- `python -m pytest -q Session23\Bai15`: **6 passed** (3 test gốc và 3 test bổ sung cho chuẩn hóa/thứ tự, đếm không lặp và không làm đổi đầu vào).
- Pylance xác nhận không có lỗi cú pháp ở `gop_khach_ai.py` và `test_gop_khach_ai.py`.
