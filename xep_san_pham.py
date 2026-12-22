"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import re
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    product_code = str(code).strip().upper()
    if not re.fullmatch(r"DMX\d{3}", product_code):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    if any(product[0].casefold() == product_code.casefold() for product in products):
        raise ValueError(f"Mã đã có: {product_code}")

    product_name = str(name).strip()
    if not product_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_value = str(price_text).strip()
    if not re.fullmatch(r"\d+", price_value):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price = int(price_value)
    if not 10 <= price <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([product_code, product_name, price])
    return product_code


def _comes_before(first, second):
    """So sánh hai sản phẩm theo giá tăng dần, cùng giá theo mã tăng dần."""
    return (first[2], first[0].casefold()) < (second[2], second[0].casefold())


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = [product[:] for product in products]
    comparisons = 0
    size = len(result)

    if algorithm == "selection":
        for start in range(size - 1):
            min_index = start
            for index in range(start + 1, size):
                comparisons += 1
                if _comes_before(result[index], result[min_index]):
                    min_index = index
            if min_index != start:
                result[start], result[min_index] = result[min_index], result[start]

    elif algorithm == "bubble":
        for end in range(size - 1, 0, -1):
            swapped = False
            for index in range(end):
                comparisons += 1
                if not _comes_before(result[index], result[index + 1]):
                    result[index], result[index + 1] = result[index + 1], result[index]
                    swapped = True
            if not swapped:
                break

    else:
        for index in range(1, size):
            current = result[index]
            position = index - 1
            while position >= 0:
                comparisons += 1
                if _comes_before(current, result[position]):
                    result[position + 1] = result[position]
                    position -= 1
                else:
                    break
            result[position + 1] = current

    return result, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    results = []

    for size in sizes:
        # Tạo dữ liệu ngoài phần bấm giờ và dùng cùng một đầu vào cho cả ba thuật toán.
        products = [
            [f"DMX{index:06d}", f"Sản phẩm {index}", rng.randint(10, 100000)]
            for index in range(size)
        ]
        timings = []
        for algorithm in ALGORITHMS:
            elapsed = timeit.timeit(
                lambda data=products, method=algorithm: sort_products(data, method),
                number=1
            )
            timings.append(elapsed * 1000)
        results.append((size, *timings))

    return results
