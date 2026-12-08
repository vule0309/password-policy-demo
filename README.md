# Demo 1 · Kiểm tra chính sách mật khẩu

Phần thực hành của Thành viên 1 trong đồ án Bảo mật và An toàn hệ thống thông tin. Demo chạy bằng Python 3.10 trở lên và dùng dữ liệu giả lập.

## Chạy giao diện web trên Windows

Chuẩn bị một lần trong PowerShell, tại thư mục đồ án. Nếu Flask đã được cài trong `.venv`, chuyển thẳng tới lệnh chạy `app.py`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Khi trình diễn, chạy lệnh sau rồi mở [trang demo](http://127.0.0.1:5000). Form hoạt động offline sau khi cài thư viện.

```powershell
.\.venv\Scripts\python.exe app.py
```

Nhập một mẫu giả lập vào form **Đặt mật khẩu**, rồi bấm **Kiểm tra**. Kết quả chung, số ký tự và trạng thái của từng quy tắc xuất hiện ngay dưới form. Ứng dụng chỉ lắng nghe trên máy đang chạy và không lưu mật khẩu nhập vào. Nhấn `Ctrl+C` trong PowerShell để dừng máy chủ.

## Chạy demo trong terminal

```powershell
python demo.py selftest
python demo.py policy
```

Lệnh `selftest` đối chiếu cả kết quả và lý do từ chối của bốn ca kiểm thử. Lệnh `policy` nhận một mẫu nhập và cho biết mẫu đó được chấp nhận hay từ chối, kèm lý do nếu bị từ chối.

## Chính sách của lab

Mật khẩu phải dài từ 15 đến 128 ký tự. Bộ kiểm tra so khớp toàn bộ mật khẩu với danh sách chặn, bỏ qua khác biệt chữ hoa và chữ thường. Chính sách không bắt buộc chữ hoa, chữ số hoặc ký tự đặc biệt. Kết quả chấp nhận chỉ xác nhận mẫu đáp ứng các quy tắc của lab.

## Ca kiểm thử

| Mã | Mẫu giả lập | Kỳ vọng | Lý do |
|---|---|---|---|
| TC01 | `123456` | Từ chối | Có 6 ký tự và nằm trong danh sách chặn |
| TC02 | `demoTeam11` | Từ chối | Chỉ có 10 ký tự và không nằm trong danh sách chặn |
| TC03 | `password password password` | Từ chối | Có 26 ký tự nhưng nằm trong danh sách chặn |
| TC04 | `may tre song la trang` | Chấp nhận | Có 21 ký tự và không nằm trong danh sách chặn |

## Trình bày trong 2 phút

1. Nêu hai quy tắc của lab. Mật khẩu phải dài 15–128 ký tự và toàn bộ mẫu nhập được đối chiếu với danh sách chặn.
2. Nhập **TC02** (`demoTeam11`) để cho thấy mẫu 10 ký tự bị từ chối vì độ dài.
3. Nhập **TC03** (`password password password`) để cho thấy mẫu 26 ký tự qua kiểm tra độ dài nhưng bị danh sách chặn từ chối.
4. Nhập **TC04** (`may tre song la trang`) để cho thấy mẫu 21 ký tự đạt cả hai quy tắc. Đối chiếu với TC03 để giải thích tác dụng riêng của danh sách chặn.

Dùng kết quả của `selftest` để đối chiếu cả bốn ca trong báo cáo.

Ngưỡng tối thiểu 15 ký tự tham khảo hướng dẫn của NIST cho trường hợp mật khẩu là yếu tố xác thực duy nhất. Giới hạn 128 ký tự và danh sách chặn là quy tắc mẫu của lab. [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)
