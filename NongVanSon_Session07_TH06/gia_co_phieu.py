"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000."""
    try:
        value = int(text.strip())
        if str(value) != text.strip() or value < 1000 or value > 10000000:
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(value)
    return len(prices)


def recent_average(prices, k):
    """Trả về k giá gần nhất và trung bình làm tròn xuống; rỗng trả ([], None)."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    if not prices:
        return [], None
    recent = prices[-k:]
    return recent, sum(recent) // len(recent)


def best_trade(prices):
    """Trả về (phiên mua, phiên bán, lãi) tốt nhất; không có lãi trả None.

    Duyệt từ trái sang phải, chỉ cập nhật khi lãi lớn hơn để giữ phiên bán
    sớm nhất và giá mua sớm nhất khi có nhiều phương án cùng lãi.
    """
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_index = 1
    best = None

    for sell_index in range(1, len(prices)):
        profit = prices[sell_index] - min_price
        if profit > 0 and (best is None or profit > best[2]):
            best = (min_index, sell_index + 1, profit)

        if prices[sell_index] < min_price:
            min_price = prices[sell_index]
            min_index = sell_index + 1

    return best


def benchmark(sizes, number=5):
    """Đo thời gian trung bình mỗi lần best_trade (ms) và kích thước list (byte)."""
    rows = []
    for n in sizes:
        prices = make_big_prices(n)
        elapsed = timeit.timeit(lambda: best_trade(prices), number=number)
        milliseconds = elapsed * 1000 / number
        rows.append((n, milliseconds, sys.getsizeof(prices)))
    return rows
