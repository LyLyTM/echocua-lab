# echocua-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
"EchoCUA: Accelerating Computer-Use Agents with Lossless Speculation
on Tokens and Screenshots" (arXiv:2612.47105, Xiangru Jian, Zhiang Wu,
Lingwei Gu, Wei Pang, Jimmy Lin, Hong Zhang, nộp 29/12/2026). Chỉ đọc
abstract chính thức nên không chạy computer-use agent nào; lab kiểm
tra các tỉ lệ in ra tự hàm ý điều gì và phần nào không có số đi kèm.

## Abstract nói gì

Computer-use agent luân phiên gọi LLM đa phương thức và chờ giao diện
cập nhật sau hành động. EchoCUA tăng tốc "lossless" hai phía: khi
decoding, gộp ứng viên tiếp nối lấy lại từ các phản hồi trước với ứng
viên từ một draft model nhẹ thành cây speculation, xác minh trong một
lượt forward duy nhất; sau mỗi hành động, ổn định thị giác thích ứng
thả ảnh chụp sớm, đồng thời prefill ngữ cảnh chung và chạy suy luận
speculative trên các ảnh chụp ứng viên. Trên OSWorld và MobileWorld:
tăng tốc decoding 1,55x–3,09x, giảm thời gian tác vụ end-to-end
39,7–53,8% so baseline autoregressive, giữ nguyên tỉ lệ thành công.
Abstract không in: tên/cỡ mô hình và draft model, phần cứng, tỉ lệ
thành công tuyệt đối hay số tác vụ, tỉ lệ chấp nhận token nháp, kích
thước cây speculation, độ trễ chờ cố định của baseline, số ảnh ứng
viên, hay lượng tính toán lãng phí khi speculation sai.

## Phát hiện

- **Khoảng speedup decoding rộng gần gấp đôi**: 3,09/1,55 = 309/155
  ≈ 1,99x. Đầu thấp còn 20/31 ≈ 64,52% thời gian decoding (cắt
  11/31 ≈ 35,48%), đầu cao còn 100/309 ≈ 32,36% (cắt 209/309
  ≈ 67,64%). Abstract không nói đầu nào thuộc OSWorld, đầu nào thuộc
  MobileWorld, hay khoảng chạy trên mô hình/cấu hình nào.
- **Speedup end-to-end hàm ý thấp hơn hẳn đầu cao decoding**: giảm
  39,7% là còn 60,3%, tương đương 1000/603 ≈ 1,66x; giảm 53,8% là
  còn 46,2%, tương đương 500/231 ≈ 2,16x. Khoảng e2e (1,66–2,16x)
  hẹp và thấp hơn khoảng decoding (1,55–3,09x) — đúng kỳ vọng
  Amdahl khi decoding chỉ là một phần thời gian tác vụ.
- **Ghép cặp thấp–thấp là bất khả thi nếu chỉ decoding nhanh hơn**:
  Amdahl ngược, giảm e2e 39,7% với cắt decoding 35,48% hàm ý
  decoding chiếm 12307/11000 ≈ 111,88% thời gian baseline — vượt
  100%. Nghĩa là ở đầu thấp, phần giảm e2e không thể chỉ đến từ
  decoding: cơ chế chờ/speculation ảnh chụp phải đóng góp thật,
  hoặc hai đầu khoảng thuộc hai thiết lập khác nhau không ghép cặp
  được. Ghép cao–cao thì khả thi: hàm ý decoding chiếm
  83121/104500 ≈ 79,54% thời gian. Ghép chéo cao e2e × thấp
  decoding hàm ý 8339/5500 ≈ 151,62%, cũng bất khả thi — hai khoảng
  không tự do ghép cặp.
- **"Giữ nguyên tỉ lệ thành công" không có tỉ lệ nào để giữ**: không
  số thành công tuyệt đối, không số tác vụ, không dung sai. "Lossless"
  ở phía token là tính chất của xác minh speculation (về nguyên tắc
  không đổi phân phối đầu ra), nhưng phía ảnh chụp ứng viên là suy
  luận trên trạng thái giao diện dự đoán — nếu ảnh thật khác, phần
  prefill/speculation đó lãng phí, và abstract không in tỉ lệ đoán
  đúng ảnh hay chi phí lãng phí.
- **Động lực "GPU underutilized" không có số sử dụng GPU**: không
  mức sử dụng trước/sau, không điện năng, không thông lượng tác
  vụ/giờ. Tăng tốc độ trễ một tác vụ và tăng thông lượng hệ thống
  là hai tuyên bố khác nhau; abstract chỉ có số cho cái đầu.
- **Đồ chơi chuỗi speculation**: nếu mỗi token nháp được chấp nhận
  độc lập với xác suất p, kỳ vọng token chấp nhận liên tiếp là
  p/(1−p): p=1/2 cho 1 token, p=3/4 cho 3, p=9/10 cho 9. Abstract
  không in tỉ lệ chấp nhận nên không biết speedup 1,55–3,09x đến từ
  chấp nhận cao, cây rộng, hay lấy lại phản hồi cũ lặp lại — ba
  nguồn có chi phí bộ nhớ/tính toán rất khác nhau.

## Chạy

```bash
python3 -m unittest -v
python3 benchmark.py
```

Chỉ thư viện chuẩn Python.

## English summary

Exact-arithmetic (Fraction) audit of the numbers in the EchoCUA
abstract (arXiv:2612.47105): 1.55x–3.09x decoding speedup and
39.7–53.8% end-to-end task-time reduction on OSWorld/MobileWorld with
preserved success rate. Findings: the decoding range spans ~2x; the
implied end-to-end speedup is only ~1.66–2.16x; pairing the low ends
is Amdahl-impossible from decoding alone (implied decode share
~111.9%), so screenshot speculation must contribute or the range ends
belong to different setups; "preserved success" comes with no success
rate, task count, acceptance rate, or wasted-compute figures.
