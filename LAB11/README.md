
# LAB 2 – Mã hóa đối xứng hiện đại (DES, TripleDES, AES, RC4, Twofish, AES-CTR, Python AES-CBC, SQL Server)

- **Họ tên:** Lưu Gia Luân
- **MSSV:** 1150080064
- **Lớp:** CNPM1
- **Tên lab:** LAB 2 – Mã hóa đối xứng hiện đại (`LAB2_MaHoaHienDai` + `LAB2_Python`)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
|---|---|
| Hệ điều hành | Windows 11 |
| JDK / Maven | OpenJDK `17.0.17` (Eclipse Temurin), Apache Maven `3.9.12` |
| SQL Server | Microsoft SQL Server Express `16.00.1220` (`.\SQLEXPRESS`, TCP `127.0.0.1:1433`, Mixed Mode) |
| Thư viện Java | `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre11`, `org.bouncycastle:bcprov-jdk18on:1.78.1` |
| Python | Python 3.13 + `cryptography` (chạy `aes_cbc_gui.py`) |
| Cơ sở dữ liệu | `LAB2_MaHoaHienDai`, bảng `dbo.app_users` và `dbo.crypto_history`, tài khoản `lab2_user` (`db_datareader`, `db_datawriter`) |
| Package / Main class | `week_02` / `week_02.frm_Menu` |

## Cách dựng môi trường

1. Chạy các script SQL trong `C:\BaoMat\LAB2_MaHoaHienDai\03_SQL_SERVER\` trên `.\SQLEXPRESS`:
   - `01_Tao_CSDL.sql`: tạo database `LAB2_MaHoaHienDai`, bảng `dbo.app_users` và `dbo.crypto_history`.
   - `02_Tao_Tai_Khoan_SQL.sql`: tạo login/user `lab2_user` (mật khẩu lab `LabUser@2026`).
2. Tạo project Maven `C:\BaoMat\LAB2_MaHoaHienDai` với `pom.xml` (`mssql-jdbc` + `bcprov-jdk18on`, Java 17, UTF-8).
3. Tạo đủ các lớp trong `week_02`: `CipherUtil`, `FileTextIO`, `DbConfig`, `HistoryDao`, `UserDao`, `DESCipher`, `TripleDESCipher`, `AESCipher`, `RC4Cipher`, `TwofishCipher`, `AESCTRCipher` và 9 form Swing (`frm_Menu`, `frm_KetNoiSQL`, `frm_LichSu`, `frm_DES`, `frm_TripleDES`, `frm_AES`, `frm_RC4`, `frm_Twofish`, `frm_AES_CTR`).
4. Tạo `C:\BaoMat\LAB2_Python\aes_cbc_gui.py`, cài `python -m pip install cryptography`, chạy kiểm thử `python aes_cbc_gui.py --self-test`.
5. Biên dịch bằng `mvn clean compile`, chạy `frm_Menu`, kết nối SQL Server, kiểm thử từng bài và đối chiếu bằng `03_SQL_SERVER\03_Kiem_Tra_Du_Lieu.sql`.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
|---|---|---|
| 2.1 `DES` (`Xin chào Lab 2 - Mã hóa hiện đại!`, Key `12345678`) | Đạt | Giải mã đúng; sai khóa (`87654321`) báo lỗi `Given final block not properly padded` |
| 2.2 `TripleDES` (Key 24 ký tự) | Đạt | Giải mã đúng; ghi nhận `ENCRYPT`/`DECRYPT` vào `dbo.crypto_history` |
| 2.3 `AES + Login` (`sinhvien01`, `MatKhauAES@2026`) | Đạt | Register + Login cấp Ticket 32 ký tự HEX; Encrypt/Decrypt thành công |
| 2.4 `RC4` (`Plaintext`, Key `Key`) | Đạt | Bản mã HEX đúng `BBF316E8D940AF0AD3` |
| 2.5 `Twofish` (`Twofish@Lab2`, Generate IV) | Đạt | Dùng BouncyCastle `TwofishEngine` CBC; giải mã đúng |
| 2.6 `AES-CTR` (Key 32B + Nonce 12B) | Đạt | Chế độ CTR không đệm; giải mã đúng |
| 2.6 `AES-CBC (Python)` (`aes_cbc_gui.py --self-test`) | Đạt | `SELF-TEST OK: 4 thông điệp mã hóa/giải mã đúng, sai khóa bị phát hiện.` |
| SQL Server (`frm_LichSu` & `03_Kiem_Tra_Du_Lieu.sql`) | Đạt | Đủ `14` dòng trong `dbo.crypto_history` và `1` tài khoản (`sinhvien01`) trong `dbo.app_users` |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách khắc phục |
|---|---|---|
| Cổng `14333` không mở | `SQLEXPRESS` trên máy đang lắng nghe TCP `1433` | Đặt `txt_port = "1433"` trên `frm_KetNoiSQL`, kết nối `.\SQLEXPRESS` qua `sqlcmd` |
| `py` không nhận trong PowerShell | Máy dùng lệnh `python` trực tiếp | Gọi `python` thay vì `py` |
| `ModuleNotFoundError: No module named 'cryptography'` | Chưa cài thư viện mã hóa Python | Chạy `python -m pip install cryptography` |
| `frm_Menu` đè form con khi chụp Win32 | Thứ tự `EnumWindows` đặt `frm_Menu` sau form con | Dùng `Lab2Snapper` vẽ trực tiếp từng `JFrame`/`JDialog` qua `paint(Graphics2D)` |
