import unittest

from chuoi_tang import longest_growth_streak, streak_message


class TestChuoiTang(unittest.TestCase):
    """Bo kiem thu co ban cho hai ham xu ly chuoi doanh thu."""

    def test_du_lieu_thong_thuong(self):
        revenues = [12, 15, 15, 18, 21, 25, 20, 22, 30]
        self.assertEqual(longest_growth_streak(revenues), (4, 3, 8))
        self.assertEqual(
            streak_message(revenues),
            "Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6."
        )

    def test_hai_chuoi_bang_nhau_chon_chuoi_som_hon(self):
        revenues = [5, 7, 9, 3, 4, 6]
        self.assertEqual(longest_growth_streak(revenues), (3, 1, 5))
        self.assertEqual(
            streak_message(revenues),
            "Chuỗi tăng dài nhất: 3 ngày, từ ngày 1 đến ngày 3."
        )

    def test_gia_tri_bang_nhau_khong_duoc_tinh_la_tang(self):
        revenues = [9, 8, 6, 6, 2]
        self.assertEqual(longest_growth_streak(revenues), (1, 1, 4))
        self.assertEqual(
            streak_message(revenues),
            "Chưa có hai ngày liên tiếp nào doanh thu tăng."
        )

    def test_chuoi_tang_keo_dai_den_ngay_cuoi(self):
        revenues = [4, 6, 2, 3, 5, 8]
        self.assertEqual(longest_growth_streak(revenues), (4, 3, 5))
        self.assertEqual(
            streak_message(revenues),
            "Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6."
        )

    def test_chi_co_mot_ngay(self):
        revenues = [10]
        self.assertEqual(longest_growth_streak(revenues), (1, 1, 0))
        self.assertEqual(
            streak_message(revenues),
            "Chưa có hai ngày liên tiếp nào doanh thu tăng."
        )

    def test_danh_sach_rong(self):
        revenues = []
        self.assertEqual(longest_growth_streak(revenues), (0, None, 0))
        self.assertEqual(
            streak_message(revenues),
            "Chưa có dữ liệu doanh thu."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
