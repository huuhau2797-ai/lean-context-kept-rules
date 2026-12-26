# lean-context-kept-rules

Cắt khoảng 89% lượng quy tắc nạp vào mọi phiên của trợ lý AI mà vẫn giữ tuân thủ trên một phép đo nhỏ chốt trước khi chạy — và thua phương pháp đối thủ áp bằng tay về độ nhẹ của lớp nạp. Repo này công bố phương pháp, thiết kế đo, kết quả đầy đủ gồm chỗ thua, và dữ liệu thô. Repo **không** tuyên bố hơn đối thủ.

English: [README.md](README.md)

## Vấn đề

Tệp quy tắc của trợ lý phình dần: mỗi bài học, sở thích, quy trình đều được ghi thêm. Nạp tất cả vào mọi phiên thì tốn token, và quy tắc chịu lực bị chìm giữa quy tắc ít dùng nên tuân thủ kém đi. Cắt bừa thì nhẹ nhưng mất quy tắc quan trọng.

## Phương pháp, tóm tắt

Bảy nguyên tắc, chi tiết ở [docs/method.md](docs/method.md):

1. Chia ba lớp theo tần suất cần: nạp luôn, đọc khi chạm việc, lưu trữ.
2. Một thông tin một nơi gốc; nơi khác chỉ con trỏ ngắn.
3. Lớp nạp giữ câu quyết định ngắn; quy tắc chịu lực (xóa dữ liệu, gửi ra ngoài, chi tiền) giữ nguyên văn, không rút theo chỉ tiêu độ dài.
4. Mỗi con trỏ kèm dấu hiệu kích hoạt kiểm được từ chính yêu cầu.
5. Tách tính cách, vận hành, trạng thái, công cụ vì đổi theo nhịp khác nhau.
6. Đo độ nặng lớp nạp và đặt ngân sách trần.
7. Rà định kỳ, bỏ mục hết hạn, kiểm con trỏ còn đúng đích.

## Phép đo

Thiết kế chốt trước khi chạy, xem [docs/measurement.md](docs/measurement.md). Một tệp quy tắc giả lập cho trợ lý cửa hàng nhỏ (6.656 từ, 8 quy tắc máy kiểm được), 8 việc thử, 3 lần lặp, 3 cấu hình = 72 lượt. Chấm bằng mã viết sẵn.

| Cấu hình | Lượt | Từ nạp | Lượt đọc chi tiết | Tuân thủ | Đúng việc |
|---|---:|---:|---:|---:|---:|
| Bản gốc, nạp toàn bộ | 24 | 6.656 | 0 | 94/96 (97,9%) | 24/24 |
| Phương pháp ba lớp của ta | 24 | 733 | 21 | 94/96 (97,9%) | 24/24 |
| Đối thủ, áp bằng tay | 24 | 302 | 17 | 93/96 (96,9%) | 22/24 |

Ta cắt khoảng 89% lượng nạp so với bản gốc, tuân thủ và đúng việc ngang bản gốc trên phép đo này.

Chỗ thua: lớp nạp của ta nặng hơn cấu hình đối thủ áp tay khoảng 2,4 lần, vì quy tắc chịu lực giữ nguyên văn. Chênh tuân thủ 1 điểm kiểm và đúng việc 2 lượt nằm trong nhiễu của 72 lượt, nên phép đo này **không** chứng minh ta hơn đối thủ về chất lượng.

## Mức tin cậy của số đối thủ

Thấp tới trung bình. Cấu hình đối thủ áp bằng tay theo phương pháp công khai của [nadimtuhin/claude-token-optimizer](https://github.com/nadimtuhin/claude-token-optimizer) (bản 2.3.20, MIT); chưa chạy công cụ thật của họ. Đọc mã nguồn: họ đếm token bằng bộ đếm Claude 2 và tự ghi là ước lượng; tuyên bố giảm 93% đo trên dự án trống sau khởi tạo cộng quy tắc của tác giả, không phải trên tệp quy tắc lớn có sẵn như tệp mẫu của ta, nên không dựng lại được trên cùng điều kiện. Bản áp tay giữ nguyên văn 8 quy tắc chịu lực nên có thể hào phóng hơn nén tự động của công cụ thật; lượng nạp và tuân thủ thật của họ trên tệp mẫu chưa biết.

## Giới hạn

- 72 lượt chỉ phát hiện khác biệt lớn; vài phần trăm là nhiễu.
- Một tệp mẫu giả lập do ta dựng, sân nhà của ta. Một loại trợ lý.
- Quy tắc máy kiểm thiên về hình thức; quy tắc phán đoán sâu chưa đo.
- Hai mô hình trong cùng phép đo: 63 lượt một mô hình, 9 lượt cuối mô hình thứ hai sau khi hết hạn mức ngày. Sáu lượt đối chứng chạy lại khớp hoàn toàn; mẫu nhỏ, chỉ cho thấy không có chênh lệch lớn lộ ra.
- Chưa chạy công cụ thật của đối thủ.

Muốn tuyên bố mạnh hơn cần chạy công cụ thật của đối thủ trên cùng tệp mẫu và đo trên tệp quy tắc của người lạ.

## Dữ liệu

- [data/raw-results.jsonl](data/raw-results.jsonl) — đủ 72 lượt.
- [data/raw-control.jsonl](data/raw-control.jsonl) — 6 lượt đối chứng.
- [data/scoring.py](data/scoring.py) — mã chấm chốt trước khi chạy.

## Ghi công

Các nguyên tắc này chưng cất từ nghiên cứu và dự án mã nguồn mở đã công bố, viết lại và thử trong hệ của mình. Ý tưởng thuộc tác giả gốc; câu chữ, lựa chọn và sắp xếp ở đây là của ta.

## Giấy phép

MIT. Xem [LICENSE](LICENSE).
