# LAB4 – Trao đổi khóa Diffie–Hellman và TCP Socket

Họ tên: Lưu Gia Luân  
MSSV: 1150080064  
Lớp: CNPM1  
Tên lab: LAB4 – Diffie–Hellman và TCP Socket (Alice – Bob – DESCS – Socket CLI – Socket Swing – SQL Server)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
| --- | --- |
| Hệ điều hành | Windows 10/11 (x64) |
| JDK | Eclipse Adoptium JDK 17.0.17 |
| Công cụ build | Apache Maven 3.9.12 (`maven.compiler.release` = 17, encoding UTF-8) |
| Cơ sở dữ liệu | Microsoft SQL Server 2022 Express (`.\SQLEXPRESS`), TCP/IP cổng `1433`, Mixed Mode |
| Công cụ SQL | `sqlcmd` (ODBC 17) / SSMS 21 |
| Thư viện Java | `mssql-jdbc` 12.6.4.jre11 (Diffie–Hellman 2048-bit, DES-CBC, AES-GCM, Socket có sẵn trong JDK 17) |
| Giao diện | Java Swing (`week_04`: 8 `JFrame` + 9 lớp xử lý/CLI) |

## Cách dựng môi trường

1. Tạo thư mục project `C:\BaoMat\LAB4_DHSocket`, cấu hình `pom.xml` với `groupId = vn.edu.lab`, `artifactId = LAB4_DHSocket`, `exec.mainClass = week_04.frm_Menu` và dependency `mssql-jdbc`.
2. Trên SQL Server (`.\SQLEXPRESS`), chạy `03_SQL_SERVER\01_Tao_CSDL.sql` để tạo database `LAB4_DHSocket` và bảng `dbo.EventHistory`.
3. Chạy `03_SQL_SERVER\02_Tao_User_SQL.sql` để tạo login/user `lab4_user` (mật khẩu `LabUser@2026`), cấp quyền `SELECT, INSERT` trên `dbo.EventHistory`, sau đó kiểm tra đăng nhập qua `127.0.0.1,1433`.
4. Tạo các lớp dùng chung và giao thức trong package `week_04`: `CryptoUtil`, `LocalExchange`, `FileTextIO`, `DbConfig`, `HistoryDao`, `SocketProtocol`, `socket_Server`, `socket_Client`, `ServerWorker`.
5. Tạo và hoàn thiện 8 form Swing: `frm_KetNoiSQL`, `frm_LichSu`, `frm_Alice`, `frm_Bob`, `frm_DESCS`, `frm_socket_Server`, `frm_socket_Client`, `frm_Menu`.
6. Biên dịch project bằng lệnh `mvn -o clean package` tạo `target\LAB4_DHSocket-1.0-SNAPSHOT.jar`.
7. Chạy `week_04.frm_Menu`, kết nối SQL Server qua `frm_KetNoiSQL` (`127.0.0.1`, cổng `1433`, user `lab4_user`), lần lượt kiểm thử 4.1, 4.2 (cả CLI và Swing) và đối chiếu bằng `03_SQL_SERVER\03_Kiem_Tra.sql`.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
| --- | --- | --- |
| Kết nối SQL Server (`frm_KetNoiSQL`) | Đạt | Kết nối tới `Microsoft SQL Server 16.00.1220` – `LAB4_DHSocket` qua cổng `1433` |
| Bob Generate trước Alice (`frm_Bob`) | Đạt | Hiện hộp thoại báo lỗi chưa có `data_lab4\A.pub` (Bob phải dùng chung tham số `p, g` từ Alice) |
| Trao đổi khóa Diffie–Hellman (`frm_Alice`, `frm_Bob`) | Đạt | Cả hai bên tính ra cùng vân tay SHA-256 `7BE9E7C83DBE365E` và cùng khóa DES `2E86F1223F7E1DC8` lưu tại `A.txt`, `B.txt` |
| Mã hóa / giải mã DES bằng khóa chung (`frm_DESCS`) | Đạt | Mã hóa bằng khóa Alice (`A.txt`), giải mã bằng khóa Bob (`B.txt`) ra đúng chuỗi `"Thông điệp bí mật của Alice gửi Bob"` |
| Lưu/mở bản mã và thử khóa sai (`frm_DESCS`) | Đạt | `Save to File` / `Open File` hoạt động đúng; đổi 1 ký tự khóa khi `Decrypt` báo lỗi `"Giải mã thất bại"` |
| TCP Socket dòng lệnh (`socket_Server`, `socket_Client`) | Đạt | Hai bên trao đổi khóa AES-128 trùng vân tay `E1F023200F656F05`, gửi và giải mã đúng `"Hello Server"` và `"Xin chao Lab 4"` |
| TCP Socket giao diện (`frm_socket_Server`, `frm_socket_Client`) | Đạt | Lần 1 vân tay `FC394EE29A8DACCD` gửi nhận chuỗi Unicode có dấu; `Disconnect` rồi `Connect` lại lần 2 tạo khóa mới `F10C8A47F700E5CC` |
| Client kết nối khi Server đã `Stop` | Đạt | Báo lỗi `"Không kết nối được (Server đã Start chưa?)"` |
| Lưu và kiểm tra lịch sử SQL (`frm_LichSu`, `03_Kiem_Tra.sql`) | Đạt | Ghi nhận `27` sự kiện (`TotalEvents = 27`) trong `dbo.EventHistory`, không lưu plaintext hay private key |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Kết nối SQL Server cổng `14333` thất bại | SQL Server Express trên máy đang lắng nghe TCP ở cổng `1433` | Kiểm tra port bằng `netstat` / `sqlcmd`, nhập cổng `1433` trên form `frm_KetNoiSQL` |
| `mvn clean package` không tải được thư viện từ Maven Central | Máy thực hành đang offline và thư viện local `.m2` có sẵn bản `12.6.4.jre11` | Cập nhật `mssql-jdbc` trong `pom.xml` về `12.6.4.jre11` và build bằng `mvn -o clean package` |
| `Bob's Key Generate` báo lỗi thiếu `A.pub` | Chạy Bob tạo khóa trước khi Alice sinh tham số công khai `p, g` | Thực hiện đúng thứ tự: Alice bấm `Alice's Key Generate` trước rồi mới chạy bên Bob |
| `Decrypt` trên `frm_DESCS` báo giải mã thất bại | Thay đổi 1 ký tự khóa DES làm sai khóa giải mã PKCS5Padding | Nạp lại đúng khóa từ `A.txt` hoặc `B.txt` |
| Client bấm `Connect` báo `Connection refused` | `frm_socket_Server` đang ở trạng thái `Stop` chưa mở cổng `12345` | Bấm `Start` trên `frm_socket_Server` trước khi kết nối từ Client |

