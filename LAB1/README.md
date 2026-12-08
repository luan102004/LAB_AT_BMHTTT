# LAB1 – Bắt gói tin Telnet - SSH (Examining SSH & Telnet in Wireshark)

- **Họ tên:** Lưu Gia Luân
- **MSSV:** 1150080064
- **Lớp:** CNPM1
- **Tên lab:** LAB1 – Bắt gói tin Telnet - SSH (VirtualBox + Metasploitable2 + PuTTY 0.85 + Wireshark 4.6.8)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
| --- | --- |
| Ảo hóa | Oracle VirtualBox 7.2.16 (máy ảo lưu tại `E:\VirtualBox VMs`) |
| Server VM (`Metasploitable2`) | Ubuntu Linux (kernel 2.6.24-16-server), NIC Host-Only `eth0` IP `192.168.56.10/24`, chạy `telnetd` (TCP/23) và `OpenSSH_4.7p1 Debian-8ubuntu1` (TCP/22) |
| Client & Capture Host | Windows 10 Home Single Language x64 (Build 26300), card `Ethernet 2` (`VirtualBox Host-Only Ethernet Adapter`) IP `192.168.56.1/24` |
| Phần mềm Client SSH/Telnet | PuTTY Release 0.85 (`putty.exe`, `plink.exe`), OpenSSH for Windows 9.5 (`ssh.exe`, `ssh-keygen.exe`) |
| Phần mềm bắt và phân tích gói | Wireshark 4.6.8 + TShark 4.6.8 + Npcap |

## Cách dựng môi trường

1. Dùng lại máy ảo `Metasploitable2` đã cài sẵn trên ổ E (`E:\VirtualBox VMs\Metasploitable2\`), giữ nguyên snapshot gốc `Before-LAB4`, gán card mạng `Host-only Interface 'VirtualBox Host-Only Ethernet Adapter'`.
2. Khởi động `Metasploitable2`, đăng nhập `msfadmin/msfadmin`, cấu hình IP tĩnh `sudo ifconfig eth0 192.168.56.10 netmask 255.255.255.0 up` và kiểm tra cổng dịch vụ đang mở bằng `netstat -ltn | grep -E ':22|:23'`.
3. Tạo tài khoản sinh viên trên Server: `sudo useradd -m -s /bin/bash luugialuan` và đặt mật khẩu ban đầu `1150080064` bằng `sudo chpasswd`.
4. Trên máy thật Windows (`192.168.56.1`), kiểm tra thông mạng tới `192.168.56.10` bằng `ping` và `Test-NetConnection` cho cổng `23` và `22`.
5. Chạy Wireshark 4.6.8 và TShark bắt gói trực tiếp trên giao diện `Ethernet 2` (`\Device\NPF_{4F5A0A70-319F-4CAF-B83B-F5E5500B28B2}`), sử dụng PuTTY 0.85 để thực hiện phiên Telnet và SSH.

## Các tình huống đã thực hiện

| Tình huống / Kịch bản | Kết quả | File bằng chứng & Ghi chú |
| --- | --- | --- |
| 1 – Bắt gói Telnet mật khẩu MSSV (`1150080064`) | Đạt | [lab1_telnet_simple.pcapng](captures/lab1_telnet_simple.pcapng) (582 gói, 43,9s): lọc `tcp.port == 23` và `telnet.data` thu hồi nguyên văn `luugialuan`, mật khẩu `1150080064` (frame 59–77) và các lệnh `pwd`, `ls -la`, `mkdir -p lab1_telnet_demo`, `cat lab1_telnet_demo/note.txt` |
| 2 – Bắt gói Telnet mật khẩu phức tạp >10 ký tự (`LuuGiaLuan@2026!`) | Đạt | [lab1_telnet_complex.pcapng](captures/lab1_telnet_complex.pcapng) (215 gói, 26,2s): chứng minh độ phức tạp mật khẩu không giúp mã hóa kênh truyền, frame 58–88 vẫn lộ rõ từng ký tự `LuuGiaLuan@2026!` |
| 3 – Kết nối SSH bằng PuTTY 0.85 & xác nhận Host Key | Đạt | Hiện hộp thoại `PuTTY Security Alert` với `ssh-rsa 2048 SHA256:BQHm5EoHX9GCiOLuVscegPXLQOsuPs+E9d/rrJB84rk` trước khi đăng nhập `luugialuan` |
| 4 – Bắt gói SSH (`tcp.port == 22`) và so sánh với Telnet | Đạt | [lab1_ssh_putty.pcapng](captures/lab1_ssh_putty.pcapng) (501 gói, 55,2s): quan sát được banner `SSH-2.0-PuTTY_Release_0.85`, `SSH-2.0-OpenSSH_4.7p1 Debian-8ubuntu1`, quá trình `Diffie-Hellman` và `New Keys`; toàn bộ dữ liệu sau đó đều là `Encrypted packet` |
| 5 – Demo mở rộng (Câu 3): Đăng nhập SSH bằng Public-Key Authentication | Đạt | [lab1_ssh_keyauth.pcapng](captures/lab1_ssh_keyauth.pcapng) (38 gói, 0,161s): tạo cặp khóa RSA 2048-bit tại [keys/id_rsa_luugialuan](keys/id_rsa_luugialuan), cài đặt `/home/luugialuan/.ssh/authorized_keys` (`700`/`600`) và đăng nhập tự động không cần mật khẩu (`BatchMode=yes`) |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách khắc phục |
| --- | --- | --- |
| `ssh.exe` báo `no matching host key type found. Their offer: ssh-rsa,ssh-dss` | OpenSSH 9.5 trên Windows 10/11 mặc định tắt thuật toán `ssh-rsa` (SHA-1) mà `OpenSSH_4.7p1` trên `Metasploitable2` sử dụng | Dùng PuTTY 0.85 cho kết nối tương tác hoặc thêm `-o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedAlgorithms=+ssh-rsa` khi gọi `ssh.exe` |
| Máy ảo `lab1-server` cũ treo ở `systemd-networkd-wait-online.service` | `NIC 1` gán `Internal Network 'lab-net'` không có DHCP server nên chờ mạng vô hạn | Sử dụng máy ảo `Metasploitable2` đã cài sẵn trên `E:\VirtualBox VMs` gắn card Host-Only `192.168.56.10/24` |
| `Metasploitable2` chưa có IPv4 khi mới boot xong | Card Host-Only trong VirtualBox tắt DHCP nên `eth0` chưa tự nhận IP | Đặt IP tĩnh `sudo ifconfig eth0 192.168.56.10 netmask 255.255.255.0 up` sau khi đăng nhập console |
| Attacker bên ngoài không tự bắt được gói unicast trên virtual switch | Switch cô lập lưu lượng unicast theo bảng MAC | Bắt gói trực tiếp bằng Wireshark 4.6.8 trên giao diện `Ethernet 2` tại máy Client kết nối tới Server |

## Lưu ý để kiểm tra hoặc chạy lại bài làm

- Thư mục nộp bài tại `E:\BaoMat\LAB1\` gồm:
  - Báo cáo Word: [Lab1_CNPM1_1150080064_LuuGiaLuan.docx](Lab1_CNPM1_1150080064_LuuGiaLuan.docx) (đã giữ nguyên 100% nội dung/layout gốc, chèn ảnh chụp thực tế và trả lời đủ 11 câu hỏi mục C; cần điền link YouTube ở trang đầu sau khi upload video).
  - Video thực hành thời gian thực (~16 phút 30 giây): [LAB1_QuaTrinhThucHanh.webm](LAB1_QuaTrinhThucHanh.webm).
  - Các file bắt gói Wireshark gốc: thư mục [captures/](captures/).
  - Ảnh chụp bằng chứng thực nghiệm: thư mục [screenshots/](screenshots/).
  - Cặp khóa SSH demo Câu 3: thư mục [keys/](keys/).
- Khi chạy lại trên máy có VirtualBox + `Metasploitable2`, bảo đảm máy ảo đang ở mạng Host-Only `192.168.56.x`, khởi động VM, gán `192.168.56.10` cho `eth0`, rồi mở lại các file `.pcapng` trong Wireshark với bộ lọc `tcp.port == 23` hoặc `tcp.port == 22` để đối chiếu.
