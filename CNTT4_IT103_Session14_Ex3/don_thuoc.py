"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen_medicines = set()

    # Tách từng dòng thuốc và kiểm tra theo thứ tự nhập.
    for part in text.split(","):
        item_text = part.strip()
        separator_index = -1

        # Tìm dấu x/X đứng riêng sau mã thuốc, không nhầm chữ x trong mã.
        index = len(item_text) - 1
        while index >= 0:
            is_separator = item_text[index] == "x" or item_text[index] == "X"
            has_code_before = index > 0 and item_text[index - 1].isspace()
            if is_separator and has_code_before:
                separator_index = index
                break
            index -= 1

        if separator_index == -1:
            raise ValueError("Dòng thuốc sai dạng: " + item_text)

        medicine = item_text[:separator_index].strip().upper()
        quantity_text = item_text[separator_index + 1:].strip()

        valid_medicine = 2 <= len(medicine) <= 8
        for character in medicine:
            is_letter = "A" <= character <= "Z"
            is_number = "0" <= character <= "9"
            if not is_letter and not is_number:
                valid_medicine = False

        valid_quantity = len(quantity_text) > 0
        for character in quantity_text:
            if character < "0" or character > "9":
                valid_quantity = False

        if not valid_medicine or not valid_quantity:
            raise ValueError("Dòng thuốc sai dạng: " + item_text)

        quantity = int(quantity_text)
        if quantity < 1 or quantity > 10:
            raise ValueError("Dòng thuốc sai dạng: " + item_text)

        # So sánh mã thuốc ở dạng chữ hoa để bắt trường hợp khác kiểu chữ.
        if medicine in seen_medicines:
            raise ValueError("Thuốc lặp trong đơn: " + medicine)

        seen_medicines.add(medicine)
        items.append((medicine, quantity))

    return items


def _normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())
    valid_phone = len(phone) == 10 and phone.startswith("0")
    for character in phone:
        if character < "0" or character > "9":
            valid_phone = False
    if not valid_phone:
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _normalize_phone(phone_text)
    # Chỉ cấp mã sau khi cả số điện thoại và các dòng thuốc hợp lệ.
    items = parse_items(items_text)
    order_id = "DT" + str(book["next"]).zfill(4)
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    if phone not in book["by_phone"]:
        raise ValueError("Khách " + phone + " chưa có đơn")
    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}
    medicine_order = []

    # Duyệt đơn theo thời gian tạo để giữ thứ tự ưu tiên khi hòa.
    for order_id in order_ids:
        order = book["orders"][order_id]
        for medicine, quantity in order["items"]:
            if medicine not in totals:
                totals[medicine] = 0
                medicine_order.append(medicine)
            totals[medicine] += quantity

    best_medicine = medicine_order[0]
    for medicine in medicine_order:
        if totals[medicine] > totals[best_medicine]:
            best_medicine = medicine
    return best_medicine, totals[best_medicine]


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    if order_id not in book["orders"]:
        raise ValueError("Không có đơn " + order_id)

    order = book["orders"].pop(order_id)
    phone = order["phone"]
    customer_orders = book["by_phone"][phone]
    customer_orders.remove(order_id)
    if len(customer_orders) == 0:
        del book["by_phone"][phone]
    return phone
