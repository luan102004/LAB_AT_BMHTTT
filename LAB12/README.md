
# LAB 3 – Mã hóa khóa công khai (RSA, ECC, RSA+AES, ECDSA, SQL Server)

- **Họ tên:** Lưu Gia Luân
- **MSSV:** 1150080064
- **Lớp:** CNPM1
- **Tên lab:** LAB 3 – Mã hóa khóa công khai (`LAB3_MaHoaKhoaCongKhai`)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
|---|---|
| Hệ điều hành | Windows 11 |
| JDK / Maven | OpenJDK `17.0.17` (Eclipse Temurin), Apache Maven `3.9.12` |
| SQL Server | Microsoft SQL Server Express `16.00.1220` (`.\SQLEXPRESS`, TCP `127.0.0.1:1433`, Mixed Mode) |
| JDBC Driver | `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre11` |
| Cơ sở dữ liệu | `LAB3_MaHoaKhoaCongKhai`, bảng `dbo.History`, tài khoản `lab3_user` (quyền `SELECT`, `INSERT`) |
| Package / Main class | `week_03` / `week_03.frm_Menu` |

## Cách dựng môi trường

1. Chạy các script SQL trong `03_SQL_SERVER\` trên `.\SQLEXPRESS`:
   - `01_Tao_CSDL.sql`: tạo database `LAB3_MaHoaKhoaCongKhai` và bảng `dbo.History`.
   - `02_Tao_TaiKhoan_LAB.sql`: tạo login/user `lab3_user` (mật khẩu lab `LabUser@2026`, chỉ cấp `SELECT`, `INSERT`).
2. Tạo project Maven `C:\BaoMat\LAB3_MaHoaKhoaCongKhai` với `pom.xml` khai báo `mssql-jdbc 12.8.1.jre11`, Java 17, UTF-8.
3. Tạo đủ các lớp trong `week_03`: `CryptoSupport`, `FileTextIO`, `DbConfig`, `HistoryDao`, `RSACipher`, `RSADemo`, `ECCCipher`, `RSA_AES_Cipher`, `ECCSignature` và 7 form Swing (`frm_Menu`, `frm_KetNoiSQL`, `frm_LichSu`, `frm_RSA`, `frm_ECC`, `frm_RSA_AES`, `frm_ECC_Signature`).
4. Biên dịch bằng `mvn clean compile`, chạy thử `RSADemo` (2048 & 3072 bit), sau đó chạy `frm_Menu` để kết nối SQL Server và kiểm thử từng form.
5. Đối chiếu dữ liệu lịch sử trong SQL Server bằng `03_SQL_SERVER\03_KiemTra_LichSu.sql`.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
|---|---|---|
| 3.1 `RSADemo` (`HELLO RSA`) | Đạt | RSA-2048: `248 ms`, `344` ký tự Base64, giới hạn `190` byte; RSA-3072: `638 ms`, `512` ký tự Base64, giới hạn `318` byte |
| 3.2 `frm_RSA` (`HELLO RSA`) | Đạt | Mã hóa OAEP-SHA256 và giải mã khôi phục đúng `HELLO RSA`, ghi `dbo.History` |
| 3.3 `frm_ECC` (`HELLO ECC`) | Đạt | Giải mã đúng với khóa gốc; đổi khóa mới → `AEADBadTagException: Tag mismatch!`; lưu mẫu khóa đã che `PRIVATE` |
| 3.4 `frm_RSA_AES` (`1236` ký tự) | Đạt | Mã hóa/giải mã đúng toàn văn > 1000 ký tự; sửa 1 ký tự bản mã → `AEADBadTagException: Tag mismatch!` |
| 3.5 `frm_ECC_Signature` (`THONG DIEP A`) | Đạt | `THONG DIEP A` → `VALID` (màu xanh); sửa thành `THONG DIEP B` → `INVALID` (màu đỏ) |
| SQL Server (`frm_KetNoiSQL`, `frm_LichSu`, `03_KiemTra_LichSu.sql`) | Đạt | Kết nối thành công `Microsoft SQL Server 16.00.1220`, ghi đủ `11` dòng lịch sử (`Success = 0/1`) trên cả 4 thuật toán |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách khắc phục |
|---|---|---|
| `Test-NetConnection 127.0.0.1 -Port 14333` thất bại | SQL Server `SQLEXPRESS` trên máy đang cấu hình cổng TCP mặc định `1433` | Dùng cổng `1433` trên `frm_KetNoiSQL` và kết nối `.\SQLEXPRESS` qua `sqlcmd` |
| `ClassNotFoundException: week_03.frm_Menu` / `frm_RSA` | Dùng đường dẫn tương đối `target\classes` hoặc chạy `Lab3Runner` khi `mvn clean compile` đang dọn thư mục | Biên dịch trước (`mvn clean compile`), dùng đường dẫn tuyệt đối `C:\BaoMat\LAB3_MaHoaKhoaCongKhai\target\classes` |
| `ffmpeg` trả `0` frames với `libvpx-vp9` | Bản `ffmpeg-win64.exe` đi kèm Playwright chỉ hỗ trợ `libvpx` (VP8) | Chuyển sang `-f image2pipe -vcodec mjpeg -c:v libvpx -b:v 1400k` |
| `frm_Menu` đè lên form con khi chụp Composite Win32 | Thứ tự `EnumWindows` đặt `frm_Menu` sau form con | Dùng `Lab3Snapper` vẽ trực tiếp từng `JFrame`/`JDialog` bằng `paint(Graphics2D)` để có ảnh sạch |
