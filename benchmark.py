"""In các bảng kiểm chứng cho echocua-lab."""
from fractions import Fraction

from echocua_lab import (
    DECODE_SPEEDUP,
    E2E_REDUCTION,
    decode_cut,
    decode_time_remaining,
    e2e_remaining,
    e2e_speedup,
    expected_accepted,
    implied_decode_share,
)


def pct(fr: Fraction) -> str:
    return f"{float(fr) * 100:.2f}%"


print("== Decoding: speedup -> thời gian còn lại / cắt được ==")
for s in DECODE_SPEEDUP:
    print(f"{float(s):.2f}x  còn {decode_time_remaining(s)} = {pct(decode_time_remaining(s))}"
          f"  cắt {decode_cut(s)} = {pct(decode_cut(s))}")
print(f"Tỉ lệ đầu cao/đầu thấp của khoảng speedup: "
      f"{DECODE_SPEEDUP[1] / DECODE_SPEEDUP[0]} = {float(DECODE_SPEEDUP[1] / DECODE_SPEEDUP[0]):.4f}x")

print("\n== End-to-end: % giảm -> còn lại / speedup hàm ý ==")
for r in E2E_REDUCTION:
    print(f"giảm {pct(r)}  còn {e2e_remaining(r)} = {pct(e2e_remaining(r))}"
          f"  speedup hàm ý {e2e_speedup(r)} = {float(e2e_speedup(r)):.4f}x")

print("\n== Amdahl ngược: tỉ lệ decoding hàm ý nếu chỉ decoding nhanh hơn ==")
for label, r, s in [
    ("e2e thấp x decode thấp", E2E_REDUCTION[0], DECODE_SPEEDUP[0]),
    ("e2e cao  x decode cao ", E2E_REDUCTION[1], DECODE_SPEEDUP[1]),
    ("e2e thấp x decode cao ", E2E_REDUCTION[0], DECODE_SPEEDUP[1]),
    ("e2e cao  x decode thấp", E2E_REDUCTION[1], DECODE_SPEEDUP[0]),
]:
    share = implied_decode_share(r, s)
    note = "BẤT KHẢ THI (>100%)" if share > 1 else "khả thi"
    print(f"{label}: {share} = {pct(share)}  {note}")

print("\n== Đồ chơi chuỗi speculation: p chấp nhận -> kỳ vọng token chấp nhận ==")
for p in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]:
    print(f"p={p}  kỳ vọng {expected_accepted(p)} token/vòng xác minh")
