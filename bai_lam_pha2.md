# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Đỗ Việt Anh**
- **Lớp: K25_CNTT4**
- Link repository: [github.com/vanh207/HN_K25_CNTT4_CTDL_GT_H01](https://github.com/vanh207/HN_K25_CNTT4_CTDL_GT_H01)
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Claude**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: [claude.ai/share/719f0ebc-e781-464f-8c10-f3d10f75b0cb](https://claude.ai/share/719f0ebc-e781-464f-8c10-f3d10f75b0cb)**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
                                                                                                                                   [100%]
=============================================================== warnings summary ================================================================
..\..\..\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\vieta\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ------------------------------------------------------ | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                       | Đúng                      |                    |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | Đúng                      |                    |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng                      |                    |
| TH4. Mã bảo hành không có trong hàng             | Đúng                      |                    |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                            |
| ------------------------------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | Có thể phải duyệt cả `n` node khi mã ở cuối hoặc không có trong hàng.           |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Đã biết node và node đứng trước, chỉ cần cập nhật vài tham chiếu và `_size`. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Đổi sang danh sách liên kết đôi **không làm giảm** độ phức tạp của `roi_hang`, vẫn là O(n), vì bước tìm theo mã vẫn phải duyệt tuần tự.
