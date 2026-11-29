def longest_growth_streak(revenues):
    """
    Tra ve (do dai chuoi tang, ngay bat dau tinh tu 1, so lan so sanh).

    Moi cap doanh thu lien tiep chi duoc so sanh dung mot lan.
    """
    if len(revenues) == 0:
        return 0, None, 0

    current_length = 1
    current_start = 1

    longest_length = 1
    longest_start = 1

    comparisons = 0

    # Duyet tu ngay thu hai: moi vong lap thuc hien dung mot so sanh.
    for i in range(1, len(revenues)):
        comparisons += 1

        if revenues[i] > revenues[i - 1]:
            current_length += 1
        else:
            current_length = 1
            current_start = i + 1

        # Chi cap nhat khi dai hon, nen neu bang nhau se giu chuoi xuat hien som hon.
        if current_length > longest_length:
            longest_length = current_length
            longest_start = current_start

    return longest_length, longest_start, comparisons


def streak_message(revenues):
    if len(revenues) == 0:
        return "Chưa có dữ liệu doanh thu."

    longest_length, start_day, _ = longest_growth_streak(revenues)

    if longest_length < 2:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    end_day = start_day + longest_length - 1
    return (
        f"Chuỗi tăng dài nhất: {longest_length} ngày, "
        f"từ ngày {start_day} đến ngày {end_day}."
    )


if __name__ == "__main__":
    november_revenues = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print(f"Tháng 11: {longest_growth_streak(november_revenues)}")
    print(streak_message(november_revenues))

    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))

    thousand_days = list(range(1, 1001))
    _, _, comparison_count = longest_growth_streak(thousand_days)
    print(f"1.000 ngày: {comparison_count} lần so sánh")
