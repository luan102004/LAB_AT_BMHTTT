
# LAB 1 – Mã hóa đối xứng cổ điển (Caesar, Vigenère, Rail Fence, Playfair, Transposition, Autokey, SQL Server)

- **Họ tên:** Lưu Gia Luân
- **MSSV:** 1150080064
- **Lớp:** CNPM1
- **Tên lab:** LAB 1 – Mã hóa đối xứng cổ điển (`LAB1_MaHoaCoDien`)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
|---|---|
| Hệ điều hành | Windows 11 |
| JDK / Maven | OpenJDK `17.0.17` (Eclipse Temurin), Apache Maven `3.9.12` |
| SQL Server | Microsoft SQL Server Express `16.00.1220` (`.\SQLEXPRESS`, TCP `127.0.0.1:1433`, Mixed Mode) |
| JDBC Driver | `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre11` |
| Cơ sở dữ liệu | `LAB1_MaHoaCoDien`, bảng `dbo.history`, tài khoản `lab1_user` (quyền `SELECT`, `INSERT`, `DELETE`) |
| Package / Main class | `week_01` / `week_01.frm_Menu` |

## Cách dựng môi trường

1. Chạy các script SQL trong `C:\BaoMat\LAB1_MaHoaCoDien\03_SQL_SERVER\` trên `.\SQLEXPRESS`:
   - `01_Tao_CSDL.sql`: tạo database `LAB1_MaHoaCoDien` và bảng `dbo.history`.
   - `02_Tao_Login_MAU.sql`: tạo login/user `lab1_user` (mật khẩu lab `LabUser@2026`).
2. Tạo project Maven `C:\BaoMat\LAB1_MaHoaCoDien` với `pom.xml` (`mssql-jdbc 12.8.1.jre11`, Java 17, UTF-8).
3. Tạo đủ 11 lớp xử lý (`FileTextIO`, `DbConfig`, `HistoryDao`, `CaesarCipher`, `VigenereCipher`, `RailFenceCipher`, `PlayfairCipher`, `TranspositionCipher`, `AutokeyCipher`, `CipherTongHop`, `AttackDemos`) và 11 form Swing (`frm_Menu`, `frm_KetNoiSQL`, `frm_LichSu`, `frm_Caesar`, `frm_Vigenere`, `frm_RailFence`, `frm_Playfair`, `frm_Transposition`, `frm_Autokey`, `frm_TongHop`, `frm_TanCong`).
4. Biên dịch bằng `mvn clean compile`, chạy `frm_Menu`, kết nối SQL Server, kiểm thử đủ 6 thuật toán (Bảng 1.1), form tổng hợp `frm_TongHop`, form tấn công `frm_TanCong`, và kiểm tra lại bằng `03_SQL_SERVER\03_Kiem_Tra_Du_Lieu.sql`.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
|---|---|---|
| 1.1 `Caesar` (`HELLO`, Key `3`) | Đạt | `KHOOR`; giải mã lại ra `HELLO` |
| 1.2 `Vigenère` (`HELLO`, Key `KEY`) | Đạt | `RIJVS`; giải mã lại ra `HELLO` |
| 1.3 `Rail Fence` (`HELLO WORLD`, Key `3`) | Đạt | `HOREL OLLWD`; giải mã lại ra `HELLO WORLD` |
| 1.4 `Playfair` (`HELLOWORLD`, Key `KEYWORD`) | Đạt | `GYIZSCOKCFBU`; giải mã ra `HELXLOWORLDX` (đúng có ký tự đệm `X`) |
| 1.5 `Transposition` (`BAOMAT`, Key `2,3,1`) | Đạt | `AAOTBM`; giải mã lại ra `BAOMAT` |
| 1.6 `Autokey` (`HELLO`, Key `KEY`) | Đạt | `RIJSS`; giải mã lại ra `HELLO` |
| Nâng cao 01 (`frm_TongHop`, `frm_LichSu`, SQL Server) | Đạt | Ghi đủ `6` dòng cho cả 6 thuật toán vào `dbo.history` và đối chiếu khớp với `03_Kiem_Tra_Du_Lieu.sql` |
| Nâng cao 02 (`frm_TanCong`) | Đạt | Brute Force `KHOOR` → `k = 3 (HELLO)`; Frequency `PHHW PH DIWHU WKH WRJD SDUWB` → `H/W = 21.7%`; Known Plaintext `HELLO`/`RIJVS` → `KEYKE` |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách khắc phục |
|---|---|---|
| Cổng `14333` không mở | `SQLEXPRESS` trên máy dùng cổng TCP `1433` | Đặt `txt_port = "1433"` trên `frm_KetNoiSQL`, kết nối `.\SQLEXPRESS` qua `sqlcmd` |
| Trùng tên thư mục với Lab 1 Wireshark (`C:\BaoMat\LAB1`) | Đã có bài Lab 1 Wireshark trước đó | Lưu project đúng tên `C:\BaoMat\LAB1_MaHoaCoDien` và minh chứng tại `C:\BaoMat\LAB1_CoDien_Evidence` |
| `frm_Menu` đè form con khi chụp Win32 | Thứ tự `EnumWindows` đặt `frm_Menu` sau form con | Dùng `Lab1Snapper` vẽ trực tiếp từng `JFrame` qua `paint(Graphics2D)` |
