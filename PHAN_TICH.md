# Phân tích và thiết kế: giải nén chuỗi lệnh robot

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Khi không hợp lệ |
|---|---|---|---|
| `decode_v1(commands)` | Chuỗi `str` | Chuỗi đã giải nén | Ném `ValueError` |
| `decode_v2(commands)` | Chuỗi `str` | Chuỗi đã giải nén | Ném `ValueError` |
| `route_message(commands)` | Chuỗi `str` | In thông báo kết quả | In thông báo từ chối |

## 2. Giải pháp 1

**Ý tưởng:** Sử dụng đệ quy. Khi gặp `[` thì gọi lại hàm để giải nén nhóm bên trong. Khi gặp `]` thì trả kết quả về hàm đã gọi.

**Minh họa:** `2[L3[R]]D`

- Giải nén `R` → `R`.
- Nhân 3, ghép `L` → `LRRR`.
- Nhân 2 → `LRRRLRRR`.
- Thêm `D` → `LRRRLRRRD`.

**Mã giả:**

```text
Tạo result rỗng
Đọc từng ký tự:
    Nếu là lệnh: thêm vào result
    Nếu là số: đọc repeat
    Nếu gặp [: gọi đệ quy
    Nếu gặp ]: trả về result
Trả về kết quả
```

## 3. Giải pháp 2

**Ý tưởng:** Sử dụng Stack để lưu kết quả bên ngoài và số lần lặp. Khi gặp `]`, lấy dữ liệu ra để ghép với nhóm vừa giải nén.

**Minh họa:** `2[L3[R]]D`

- Gặp `2[` → push `("", 2)`.
- Gặp `L` → current = `"L"`.
- Gặp `3[` → push `("L", 3)`.
- Gặp `R` → current = `"R"`.
- Gặp `]` → pop, được `"LRRR"`.
- Gặp `]` → pop, được `"LRRRLRRR"`.
- Thêm `D` → `"LRRRLRRRD"`.

**Mã giả:**

```text
Tạo Stack rỗng
Duyệt từng ký tự:
    Nếu là số: đọc repeat
    Nếu gặp [: push dữ liệu vào Stack
    Nếu là lệnh: thêm vào current
    Nếu gặp ]: pop và ghép kết quả
Trả về current
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| Lồng 1.000 tầng | Đo thực tế | Đo thực tế | 1.000 lần gọi hàm | 1.000 push, 1.000 pop |
| Lồng 2.000 tầng | Có thể lỗi | Đo thực tế | 2.000 lần gọi hàm | 2.000 push, 2.000 pop |
| Lồng 4.000 tầng | Có thể lỗi | Đo thực tế | 4.000 lần gọi hàm | 4.000 push, 4.000 pop |
| Phẳng 100.000 lệnh | Đo thực tế | Đo thực tế | 100.000 ký tự | 100.000 ký tự |

**Phiên bản Python và máy đo:**

- Python: Điền kết quả `python --version`.
- Hệ điều hành: Windows.
- CPU, RAM: Điền thông tin máy tính.
- Công cụ: `timeit`.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n + m) | O(n + m) |
| Bộ nhớ phụ | O(d) | O(d) |
| Kết quả đo | Điền sau khi đo | Điền sau khi đo |
| Dễ đọc | Khó hiểu hơn nếu chưa quen đệ quy | Dễ theo dõi từng bước Stack |
| Phù hợp | Chuỗi lồng ít tầng | Chuỗi lồng nhiều tầng |

**Giải pháp được chọn và lý do:**

Chọn giải pháp 2 vì sử dụng Stack và vòng lặp, không bị giới hạn độ sâu đệ quy của Python. Phù hợp với yêu cầu xử lý chuỗi lồng 3.000 tầng.

## 6. Chạy tay

Với chuỗi `2[L3[R]]D`:

| Ký tự | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| `2[` | Gọi đệ quy | Push `("", 2)` |
| `L` | Thêm L | current = L |
| `3[` | Gọi đệ quy | Push `("L", 3)` |
| `R` | Thêm R | current = R |
| `]` | Trả R, nhân 3 | Pop, được LRRR |
| `]` | Trả LRRR, nhân 2 | Pop, được LRRRLRRR |
| `D` | Thêm D | Thêm D |

**Độ sâu lồng lớn nhất mỗi giải pháp chịu được:**

- Giải pháp 1: Phụ thuộc giới hạn đệ quy Python, mặc định thường khoảng 1.000 mức.
- Giải pháp 2: Phụ thuộc bộ nhớ, không bị giới hạn đệ quy Python.