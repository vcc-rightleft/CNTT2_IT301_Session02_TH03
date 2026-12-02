SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]

BAGGAGE_LIMIT = 20


def make_passengers():
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    code = text.strip().upper()

    # Kiểm tra đúng 2 chữ cái và 3 chữ số
    if (
        len(code) != 5
        or not code.isascii()
        or not code[:2].isalpha()
        or not code[2:].isdigit()
    ):
        raise ValueError(
            "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số"
        )

    return code


def parse_count(text):
    message = "Số hành khách phải là số nguyên dương"

    try:
        count = int(text.strip())
    except ValueError:
        raise ValueError(message)

    if count <= 0:
        raise ValueError(message)

    return count


def first_k(passengers, k):
    # Lấy tối đa k người đầu
    return passengers[:k]


def last_k(passengers, k):
    # Lấy tối đa k người cuối, giữ nguyên thứ tự
    if k <= 0:
        return []

    return passengers[-k:]


def find_linear(passengers, code):
    code = normalize_code(code)
    comparisons = 0

    # Tìm kiếm tuần tự: O(n)
    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

    return None, comparisons


def find_early_stop(passengers, code):
    code = normalize_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

        # Danh sách đã xếp tăng dần
        if passenger[0] > code:
            break

    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    code = normalize_code(code_text)
    name = name.strip()

    # Tìm vị trí chèn và kiểm tra mã trùng
    index = 0

    while index < len(passengers):
        current_code = passengers[index][0]

        if current_code == code:
            raise ValueError(
                f"Mã đặt chỗ {code} đã check-in"
            )

        if current_code > code:
            break

        index += 1

    if not name:
        raise ValueError(
            "Họ tên không được để trống"
        )

    message = "Hành lý phải là số nguyên từ 0 đến 40 kg"

    try:
        kg = int(kg_text.strip())
    except ValueError:
        raise ValueError(message)

    if not 0 <= kg <= 40:
        raise ValueError(message)

    # Chỉ chèn sau khi kiểm tra toàn bộ dữ liệu
    # Thời gian O(n) do có thể dịch chuyển phần tử
    passengers.insert(index, [code, name, kg])

    # Vị trí tính từ 1
    return index + 1


def baggage_stats(passengers):
    total_kg = 0
    over_limit = 0

    # Duyệt một lần O(n), bộ nhớ phụ O(1)
    for passenger in passengers:
        total_kg += passenger[2]

        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1

    return total_kg, over_limit