from gop_khach_ai import merge_guests, count_shared, summary


def test_gop_co_ban():
    assert merge_guests(["KH07", "KH11", "KH20", "KH07"], ["KH11", "KH35", "KH20"]) == ["KH07", "KH11", "KH20", "KH35"]


def test_dem_khach_chung():
    assert count_shared(["KH07", "KH11", "KH20"], ["KH11", "KH35", "KH20"]) == 2
    assert summary(["KH07", "KH11", "KH20"], ["KH11", "KH35", "KH20"]) == "Gộp: 4 khách | Trùng giữa hai đại lý: 2"


def test_danh_sach_rong():
    assert merge_guests([], []) == [] and count_shared([], ["KH07"]) == 0


def test_chuan_hoa_va_giu_thu_tu_xuat_hien():
    assert merge_guests(
        [" kh11 ", "KH07", "kh11"], ["KH11", " kh20 "]
    ) == ["KH11", "KH07", "KH20"]


def test_dem_khach_chung_khong_tinh_lap():
    assert count_shared(
        [" kh11", "KH11 ", "KH20", "KH20"], ["kh11", "KH11", "KH35"]
    ) == 1


def test_khong_thay_doi_danh_sach_dau_vao():
    first = [" kh11 ", "KH11"]
    second = ["kh11"]
    original_first = first.copy()
    original_second = second.copy()

    merge_guests(first, second)
    count_shared(first, second)

    assert first == original_first
    assert second == original_second