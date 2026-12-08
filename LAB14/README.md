# LAB5 – Hàm băm, Chứng chỉ số X.509 và BCrypt

Họ tên: Lưu Gia Luân  
MSSV: 1150080064  
Lớp: CNPM1  
Tên lab: LAB5 – Hàm băm, Chứng chỉ số và BCrypt (MD5 – SHA-1/256/512 – Toàn vẹn tệp – X.509 – BCrypt – SQL Server)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
| --- | --- |
| Hệ điều hành | Windows 10/11 (x64) |
| JDK | Eclipse Adoptium JDK 17.0.17 |
| Công cụ build | Apache Maven 3.9.12 (`maven.compiler.release` = 17, encoding UTF-8) |
| Cơ sở dữ liệu | Microsoft SQL Server 2022 Express (`.\SQLEXPRESS`), TCP/IP cổng `1433`, Mixed Mode |
| Công cụ đối chiếu | `sqlcmd` (ODBC 17) / SSMS 21, `certutil.exe` (Windows) |
| Thư viện Java | `mssql-jdbc` 12.6.4.jre11, `bcprov-jdk18on` 1.76, `bcpkix-jdk18on` 1.76, `jbcrypt` 0.4 |
| Giao diện | Java Swing (`week_05`: 8 `JFrame` + 10 lớp xử lý/DAO) |

## Cách dựng môi trường

1. Tạo thư mục project `C:\BaoMat\LAB5_HamBam`, cấu hình `pom.xml` với `groupId = vn.edu.lab`, `artifactId = LAB5_HamBam`, `exec.mainClass = week_05.frm_Menu` cùng các dependency `mssql-jdbc`, `bcprov-jdk18on`, `bcpkix-jdk18on`, `jbcrypt`.
2. Trên SQL Server (`.\SQLEXPRESS`), chạy `03_SQL_SERVER\01_TAO_CSDL.sql` để tạo database `LAB5_HamBam` và 3 bảng `dbo.HashHistory`, `dbo.PasswordUsers`, `dbo.CertificateHistory`.
3. Chạy `03_SQL_SERVER\02_TAO_TAI_KHOAN.sql` để tạo login/user `lab5_user` (mật khẩu `LabUser@2026`), cấp quyền `SELECT, INSERT` trên 3 bảng, kiểm tra đăng nhập qua `127.0.0.1,1433`.
4. Tạo các lớp xử lý trong `week_05`: `HashUtil`, `FileTextIO`, `DbConfig`, `HistoryDao`, `MD5Util`, `SHAUtil`, `FileHashUtil`, `SSLUtil`, `BCryptUtil`, `UserDao`.
5. Tạo và viết mã cho 8 form Swing: `frm_KetNoiSQL`, `frm_LichSu`, `frm_MD5`, `frm_SHA`, `frm_FileHash`, `frm_SSL`, `frm_BCrypt`, `frm_Menu`.
6. Biên dịch bằng lệnh `mvn -o clean package` tạo `target\LAB5_HamBam-1.0-SNAPSHOT.jar`.
7. Chạy `week_05.frm_Menu`, kết nối SQL Server qua `frm_KetNoiSQL` (`127.0.0.1`, cổng `1433`, user `lab5_user`), kiểm thử đầy đủ Bài `5.1`–`5.5`, đối chiếu bằng `certutil` và truy vấn `03_SQL_SERVER\03_KIEM_TRA.sql`.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
| --- | --- | --- |
| Kết nối SQL Server (`frm_KetNoiSQL`) | Đạt | Kết nối thành công tới `Microsoft SQL Server 16.00.1220` – `LAB5_HamBam` qua cổng `1433` |
| Hàm băm MD5 (`frm_MD5`) | Đạt | `"abc"` → `900150983cd24fb0d6963f7d28e17f72`; `"abd"` khác hoàn toàn; văn bản dài vẫn 32 ký tự; `""` → `d41d8cd98f00b204e9800998ecf8427e` |
| Họ hàm băm SHA (`frm_SHA`) | Đạt | Kiểm thử `"abc"`, `"abd"` và `"Văn bản tiếng Việt có dấu"` đúng độ dài 40 / 64 / 128 ký tự HEX |
| Toàn vẹn tệp SHA-256 (`frm_FileHash`) | Đạt | `hopdong.txt` → `0d5db676...896cb` (khớp `certutil -hashfile`), lưu `.sha256` cho `MATCH`; sửa `10.000.000` → `90.000.000` cho `MISMATCH`; sửa lại cho `MATCH` |
| Chứng chỉ X.509 tự ký (`frm_SSL`) | Đạt | Tạo chứng chỉ RSA 2048-bit, `SHA256withRSA`, lưu `.pem.txt`/`.crt`, kiểm tra `certutil -dump` báo `Signature matches Public Key`; để trống `CN` báo lỗi |
| Băm & xác thực mật khẩu BCrypt (`frm_BCrypt`) | Đạt | `MatKhau@123` băm 2 lần ra 2 chuỗi 60 ký tự khác salt, `Verify` đúng/sai chính xác; mật khẩu `123` (< 8 ký tự) báo lỗi |
| Đăng ký / Đăng nhập & Lịch sử SQL Server | Đạt | `Register SQL` chỉ lưu chuỗi `$2a$12$...` vào `dbo.PasswordUsers`; `frm_LichSu` và `03_KIEM_TRA.sql` hiển thị đủ dữ liệu 3 bảng |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Kết nối SQL Server cổng `14333` thất bại | SQL Server Express trên máy đang mở TCP ở cổng `1433` | Nhập cổng `1433` trên form `frm_KetNoiSQL` |
| `mvn clean package` báo lỗi DNS `repo.maven.apache.org` | Máy offline và trong `.m2` có sẵn `mssql-jdbc` `12.6.4.jre11`, BouncyCastle `1.76`, `jbcrypt` `0.4` | Cập nhật phiên bản dependency trong `pom.xml` khớp cache `.m2` và build bằng `mvn -o clean package` |
| `maven-clean-plugin` không xóa được `target\lib\*.jar` khi chạy demo | JVM đang chạy nạp trực tiếp JAR từ `target\lib` | Tách thư mục thư viện chạy riêng ở ngoài `target` để `mvn clean package` không bị khóa file |
| Để trống `CN` khi tạo chứng chỉ hoặc mật khẩu `< 8` ký tự | Kiểm tra đầu vào của `SSLUtil.generate` và `BCryptUtil.hash` chặn dữ liệu không hợp lệ | Nhập `CN` hợp lệ (ví dụ `lab5.local`) và mật khẩu từ 8 ký tự trở lên |

