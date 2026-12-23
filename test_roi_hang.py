"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for ma in ["BH01", "BH02", "BH03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH03") is True
    assert q.to_list() == ["BH01", "BH02"]
    assert q.size() == 2
    assert q.head.value == "BH01"
    assert q.tail.value == "BH02"
    assert q.tail.next is None

    # máy đến sau vẫn phải được nối đúng vào cuối hàng
    q.enqueue("BH04")
    assert q.to_list() == ["BH01", "BH02", "BH04"]


def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for ma in ["BH01", "BH02", "BH03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH01") is True
    assert q.to_list() == ["BH02", "BH03"]
    assert q.size() == 2
    assert q.head.value == "BH02"
    assert q.tail.value == "BH03"
    assert q.tail.next is None

    # máy đến sau vẫn phải được nối đúng vào cuối hàng
    q.enqueue("BH04")
    assert q.to_list() == ["BH02", "BH03", "BH04"]