"""Kiểm chứng số học chính xác (Fraction) các con số trong abstract
EchoCUA (arXiv:2612.47105). Chỉ dùng thư viện chuẩn.

Abstract in: tăng tốc decoding 1,55x-3,09x, giảm thời gian tác vụ
end-to-end 39,7-53,8% so baseline autoregressive trên OSWorld và
MobileWorld, giữ nguyên tỉ lệ thành công (không in tỉ lệ).
"""
from fractions import Fraction

DECODE_SPEEDUP = (Fraction(155, 100), Fraction(309, 100))  # 1,55x, 3,09x
E2E_REDUCTION = (Fraction(397, 1000), Fraction(538, 1000))  # 39,7%, 53,8%


def decode_time_remaining(speedup: Fraction) -> Fraction:
    """Thời gian decoding còn lại theo tỉ lệ của baseline."""
    return Fraction(1, 1) / speedup


def decode_cut(speedup: Fraction) -> Fraction:
    """Phần thời gian decoding cắt được."""
    return 1 - decode_time_remaining(speedup)


def e2e_remaining(reduction: Fraction) -> Fraction:
    return 1 - reduction


def e2e_speedup(reduction: Fraction) -> Fraction:
    """Hệ số tăng tốc end-to-end hàm ý từ % giảm thời gian."""
    return Fraction(1, 1) / e2e_remaining(reduction)


def implied_decode_share(e2e_reduction: Fraction, speedup: Fraction) -> Fraction:
    """Nếu CHỈ decoding nhanh hơn (chờ sau hành động không đổi), tỉ lệ
    thời gian baseline phải là decoding để giải thích mức giảm e2e.
    Giá trị > 1 là bất khả thi: phần giảm còn lại phải đến từ cơ chế
    chờ/speculation ảnh chụp, hoặc hai đầu khoảng không ghép cặp."""
    return e2e_reduction / decode_cut(speedup)


def expected_accepted(p: Fraction) -> Fraction:
    """Đồ chơi chuỗi speculation: mỗi token nháp được chấp nhận độc lập
    với xác suất p, kỳ vọng số token chấp nhận liên tiếp trước lần
    từ chối đầu tiên là p/(1-p)."""
    if not 0 <= p < 1:
        raise ValueError("p phải trong [0, 1)")
    return p / (1 - p)


def overlap_saving(wait: Fraction, prefill: Fraction) -> Fraction:
    """Đồ chơi chồng lấp: prefill chạy song song trong lúc chờ giao
    diện ổn định, tiết kiệm tối đa min(wait, prefill) nếu speculation
    đúng; nếu ảnh ứng viên sai, phần prefill đó lãng phí."""
    return min(wait, prefill)
