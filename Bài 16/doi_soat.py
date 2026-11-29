"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """
    Giải pháp 1: chuẩn hóa hai bản sao, sắp xếp rồi so sánh.

    Thời gian: O(n log n) do sắp xếp; bộ nhớ phụ: O(n).
    Không thay đổi hai list đầu vào.
    """
    if len(ours) != len(carrier):
        return False

    normalized_ours = [normalize_code(code) for code in ours]
    normalized_carrier = [normalize_code(code) for code in carrier]

    normalized_ours.sort()
    normalized_carrier.sort()

    return normalized_ours == normalized_carrier


def same_orders_v2(ours, carrier):
    """
    Giải pháp 2: chuẩn hóa rồi so sánh số lần xuất hiện bằng list.count().

    Thời gian: O(n^2) do count() quét list cho từng mã;
    bộ nhớ phụ: O(n) cho hai list đã chuẩn hóa.
    Không dùng set/dict/collections và không sửa list đầu vào.
    """
    if len(ours) != len(carrier):
        return False

    normalized_ours = [normalize_code(code) for code in ours]
    normalized_carrier = [normalize_code(code) for code in carrier]

    for code in normalized_ours:
        if normalized_ours.count(code) != normalized_carrier.count(code):
            return False

    return True


def reconcile_message(ours, carrier):
    """
    Dùng giải pháp V1 để đối soát.

    Thời gian: O(n log n); bộ nhớ phụ: O(n).
    Kiểm tra số lượng trước để trả về ngay nếu hai bên khác số đơn.
    """
    if len(ours) == 0 and len(carrier) == 0:
        return "Chưa có đơn để đối soát."

    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."

    if same_orders_v1(ours, carrier):
        return f"Khớp {len(ours)} đơn."

    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)
