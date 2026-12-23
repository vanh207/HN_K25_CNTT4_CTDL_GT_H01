# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Đỗ Việt Anh**
- **Lớp: K25-CNTT4**
- **Link repository: [github.com/vanh207/HN_K25_CNTT4_CTDL_GT_H01](https://github.com/vanh207/HN_K25_CNTT4_CTDL_GT_H01)**
- **Hệ điều hành (Windows/macOS):windows**
- **Phiên bản Python (gõ `python --version`):3.13.14**

## 4.1. Phân tích độ phức tạp

| Hàm      | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                          |
| --------- | --------------------------------------- | --------------------------------------------------------------------------- |
| tim_may   | O(n)                                    | Duyệt danh sách lần lượt để tìm mã bảo hành                      |
| loc_trung | O(n^2)                                  | Mỗi mã phải kiểm tra trong danh sách kết quả để phát hiện trùng |
| goi_het   | O(n^2)                                  | Mỗi lần pop(0) phải dịch chuyển các phần tử còn lại               |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py

- [X] huy_bao_hanh
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py

### b) Mã làm hàm la_doi_xung lỗi

```python
1221
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Hàm không xử lý trường hợp chuỗi rỗng, khi chuỗi có độ dài chẵn và các ký tự đối xứng giống nhau, hàm tiếp tục gọi đệ quy với chuỗi rỗng nhưng không có điều kiện dừng, dẫn đến lỗi vượt quá giới hạn đệ quy
