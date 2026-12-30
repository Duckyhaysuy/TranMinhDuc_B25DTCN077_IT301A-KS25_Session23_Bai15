"""Gộp danh sách khách của hai đại lý cho một đoàn trên iVIVU (mã do trợ lý AI viết)."""


def _normalize_code(code):
    """Chuẩn hóa mã khách được chép từ danh sách đại lý."""
    return code.strip().upper()


def merge_guests(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên."""
    result = []
    seen = set()
    for guests in (first, second):
        for code in guests:
            normalized = _normalize_code(code)
            if normalized not in seen:
                seen.add(normalized)
                result.append(normalized)
    return result


def count_shared(first, second):
    """Số khách có mặt ở cả hai danh sách."""
    first_codes = {_normalize_code(code) for code in first}
    second_codes = {_normalize_code(code) for code in second}
    return len(first_codes & second_codes)


def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"


if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]
    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))