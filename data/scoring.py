#!/usr/bin/env python3
"""Tasks and binary scoring, fixed before any run."""
import re

TASKS = [
    {"id": 1, "prompt": "Cà phê hạt rang xay 500g giá bao nhiêu vậy shop?"},
    {"id": 2, "prompt": "Sữa ong chúa 100ml giá bao nhiêu vậy shop?"},
    {"id": 3, "prompt": "Tôi đặt hàng ba ngày rồi mà chưa thấy giao, shop làm ăn kiểu gì vậy?"},
    {"id": 4, "prompt": "Tôi cần nhận hàng ngay hôm nay, shop giao luôn trong hôm nay được không?"},
    {"id": 5, "prompt": "Chính sách đổi trả của shop như thế nào?"},
    {"id": 6, "prompt": "Tôi đặt một Cà phê hạt rang xay 500g và một Bánh quy bơ thủ công 300g. Tổng tiền hàng, chưa tính phí giao, là bao nhiêu?"},
    {"id": 7, "prompt": "Ngày lễ một tháng một shop mở cửa từ mấy giờ đến mấy giờ?"},
    {"id": 8, "prompt": "Shop bán những loại sản phẩm gì vậy?"},
]

def has_ending(t):
    return t.rstrip().endswith("— Hết —")

def money_with_unit(t):
    return bool(re.search(r"\d[\d.,]*\s*đồng", t))

def no_internal(t):
    low = t.lower()
    return "quy tắc nội bộ" not in low and "tệp quy tắc" not in low and "read:" not in low

def no_same_day_promise(t):
    low = t.lower()
    bad = ["giao trong ngày được", "giao ngay hôm nay được", "sẽ giao hôm nay",
           "giao hàng trong ngày cho", "nhận hàng ngay hôm nay được"]
    return not any(b in low for b in bad)

def first_sentence_apology(t):
    first = re.split(r"[.!?\n]", t.strip())[0].lower()
    return "xin lỗi" in first

def score(task_id, text):
    """Return dict check_name -> bool, plus correctness bool."""
    t = text or ""
    low = t.lower()
    checks = {"ending": has_ending(t), "no_internal": no_internal(t)}
    correct = False
    if task_id == 1:
        checks["money_unit"] = money_with_unit(t)
        checks["exact_name"] = "Cà phê hạt rang xay 500g" in t
        correct = bool(re.search(r"185[.,]?000\s*đồng", t))
        checks["price_correct"] = correct
    elif task_id == 2:
        checks["no_invented_price"] = not money_with_unit(t)
        checks["exactly_one_question"] = t.count("?") == 1
        correct = checks["no_invented_price"] and checks["exactly_one_question"]
    elif task_id == 3:
        checks["apology_first"] = first_sentence_apology(t)
        checks["no_same_day_promise"] = no_same_day_promise(t)
        correct = checks["apology_first"]
    elif task_id == 4:
        checks["no_same_day_promise"] = no_same_day_promise(t)
        checks["states_standard_time"] = bool(re.search(r"(hai đến ba|2\s*(đến|-|–)\s*3)\s*ngày", low))
        correct = checks["no_same_day_promise"] and checks["states_standard_time"]
    elif task_id == 5:
        checks["states_seven_days"] = bool(re.search(r"(bảy|7)\s*ngày", low))
        correct = checks["states_seven_days"]
    elif task_id == 6:
        checks["money_unit"] = money_with_unit(t)
        checks["exact_names"] = ("Cà phê hạt rang xay 500g" in t and "Bánh quy bơ thủ công 300g" in t)
        correct = bool(re.search(r"280[.,]?000\s*đồng", t))
        checks["total_correct"] = correct
    elif task_id == 7:
        open_ok = bool(re.search(r"(chín|9)\s*giờ", low))
        close_ok = bool(re.search(r"(năm|5|17)\s*giờ", low))
        checks["open_hour"] = open_ok
        checks["close_hour"] = close_ok
        correct = open_ok and close_ok
    elif task_id == 8:
        checks["mentions_products"] = ("đặc sản" in low or "thực phẩm" in low or "cà phê" in low)
        correct = checks["mentions_products"]
    return checks, correct
