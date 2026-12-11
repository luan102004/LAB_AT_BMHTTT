
# LAB 8 – Local DNS Attack (DNS Spoofing & Cache Poisoning trên pfSense + BIND9)

- **Họ tên:** Lưu Gia Luân
- **MSSV:** 1150080064
- **Lớp:** CNPM1
- **Tên lab:** LAB 8 – Local DNS Attack (pfSense + BIND9 + Scapy + Wireshark)

## Phiên bản môi trường

| Thành phần | Phiên bản / cấu hình |
|---|---|
| Ảo hóa | Oracle VirtualBox 7.2 (máy thật Windows) |
| pfSense-LAB6 | pfSense CE – LAN `10.6.0.1/24`, DMZ `172.16.6.1/24`, MGMT `192.168.56.254`, DNSLAB (`OPT3`) `10.9.0.1/24` |
| LAB8-DNS-SERVER | Ubuntu Server 24.04.3 LTS – `10.9.0.10/24`, BIND9 (recursive/caching resolver, `lab9.test` master + `static-stub` cho `external.lab9.test` -> `172.16.6.20`) |
| LAB8-VICTIM | Ubuntu 24.04.3 LTS – `10.9.0.100/24`, `systemd-resolved` DNS trỏ về `10.9.0.10` |
| kali-linux-2026.2-virtualbox-amd64 | Kali Linux `6.19.14` – `eth0` `192.168.56.200/24`, `eth1` `10.9.0.200/24`, Scapy `2.7.01` + Wireshark + `tcpdump` |
| LAB8-APP-TEST | Ubuntu 24.04.3 LTS – `172.16.6.20/24` (DMZ), `auth_dns_delayed.py` mô phỏng authoritative DNS có độ trễ |
| LAB8-DMZ-WEB | Ubuntu 24.04.3 LTS + `nginx` – `172.16.6.10/24` (DMZ), web hợp lệ `www.lab9.test` / `www.external.lab9.test` |

## Cách dựng môi trường

1. Tạo một VM nền sạch `LAB8-UBUNTU-BASE` (`Ubuntu 24.04.3 LTS`, `--cpus 1 --ioapic on`, cài `bind9`, `bind9utils`, `dnsutils`, `nginx`, `curl`, `net-tools`) và linked-clone ra 4 VM: `LAB8-DNS-SERVER`, `LAB8-VICTIM`, `LAB8-APP-TEST`, `LAB8-DMZ-WEB` lưu trên ổ `E:\VirtualBox VMs\`.
2. Cấu hình trên `pfSense-LAB6` interface `DNSLAB` (`OPT3`, `10.9.0.1/24`) cùng 5 firewall rules cô lập theo đúng thứ tự: Pass `10.9.0.10 -> 172.16.6.20:53`, Pass `10.9.0.0/24 -> 172.16.6.10:80`, Block+Log sang LAN (`10.6.0.0/24`), Block+Log sang MGMT (`192.168.56.0/24`), Block+Log Any.
3. Cấu hình BIND9 trên `LAB8-DNS-SERVER` (`named.conf.options`, `named.conf.local` dùng `static-stub`, `db.lab9.test`, `db.10.9.0`), kiểm tra bằng `named-checkconf` và `named-checkzone`.
4. Chạy `auth_dns_delayed.py` trên `LAB8-APP-TEST` (`172.16.6.20:53`) và bật `nginx` trên `LAB8-DMZ-WEB` (`172.16.6.10:80`).
5. Trên `kali` (`eth1` `10.9.0.200/24`, bật tạm `nicpromisc2 allow-all`), chạy HTTP giả lập trên cổng 80 (`~/LAB8/fake_site`) và script `~/LAB8/dns_spoof_lab9.py` cho Task 2 (`--mode victim`) và Task 3 (`--mode resolver`), đồng thời bắt gói bằng `tcpdump` -> `.pcapng` và phân tích bằng Wireshark.

## Các tình huống đã thực hiện

| Kịch bản | Kết quả | Ghi chú |
|---|---|---|
| Baseline (`www.external.lab9.test`) | Đạt | `dig @10.9.0.10` và `curl` trả về IP thật `172.16.6.10` và trang DMZ hợp lệ |
| Task 1 – `/etc/hosts` redirection | Đạt | `getent hosts` / `curl http://www.lab9.test` đi tới `10.9.0.200`, nhưng `dig @10.9.0.10 www.lab9.test +short` vẫn trả `172.16.6.10` |
| Task 2 – Direct DNS Spoofing (`--mode victim`) | Đạt | Kali thắng race (~`24.9 ms` so với ~`1.6s`), Victim nhận `10.9.0.200` và tải trang giả mạo; Wireshark ghi nhận đủ query + forged + real response |
| Task 3 – DNS Cache Poisoning (`--mode resolver`) | Đạt | Phản hồi giả tới `10.9.0.10` (~`22 ms`), `rndc dumpdb -cache` ghi nhận `www.external.lab9.test. ... A 10.9.0.200`, Victim sau khi `resolvectl flush-caches` vẫn nhận `10.9.0.200` từ cache resolver |
| Flush & Restore | Đạt | Sau `sudo rndc flush` + `sudo resolvectl flush-caches`, `www.external.lab9.test` trở về `172.16.6.10` |
| Hardening & Promiscuous Policy | Đạt | Khôi phục `named.conf.options`, dừng dịch vụ thử nghiệm, trả `Promisc Policy: deny` trên cả NIC 1 & NIC 2 của Kali |

## Lỗi gặp phải và cách khắc phục

| Lỗi | Nguyên nhân | Cách khắc phục |
|---|---|---|
| `dig @10.9.0.10 www.external.lab9.test` trả `NXDOMAIN` | Zone cha `lab9.test` là master trên cùng BIND9 nên `type forward` bị bỏ qua | Đổi `named.conf.local` sang `type static-stub; server-addresses { 172.16.6.20; };` |
| `auth_dns_delayed.py` tự tắt sau khi đóng SSH | `nohup ... &` bị systemd PAM session cleanup thu hồi | Chạy bằng `sudo systemd-run --unit=authdns ...` |
| `cap_t2` / `cap_t3` không tạo file trên Kali | `pkill -f dns_spoof_lab9.py` khớp nhầm chính chuỗi lệnh `ssh bash -c` | Dùng `pkill -f '[d]ns_spoof_lab9.py'` và `systemd-run --unit=lab8cap tcpdump ...` |
| `VERR_UNRESOLVED_ERROR` (`Unhandled error 1455`) khi boot VM thứ 6 | Thiếu commit memory trên host Windows 8 GB RAM | Giảm RAM các VM Lab 8 (`384–640 MB`, `--vram 8`) để chạy đồng thời 6 VM ổn định |
| `dig` timeout mặc định 5s khi `auth_dns_delayed.py` dùng `--delay 1.5` | BIND9 gửi nhiều truy vấn song song (`A`/`AAAA`) qua script đơn luồng | Tăng `+time=10` hoặc dùng `--delay 0.4` cho kiểm thử baseline và restore |
