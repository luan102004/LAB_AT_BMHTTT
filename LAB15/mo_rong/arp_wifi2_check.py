from scapy.all import ARP, Dot1Q, Ether, conf, sniff, sendp
import threading
import time

card = None
for iface in conf.ifaces.values():
    if "Wi-Fi 2" in iface.name:
        card = iface
        break

if card is None:
    raise SystemExit("Khong thay card Wi-Fi 2.")

gateway = "192.168.123.1"
captured = []

def listen_arp():
    pkts = sniff(iface=card, filter="arp or vlan", timeout=4)
    for pkt in pkts:
        if ARP in pkt and pkt[ARP].op == 2 and pkt[ARP].psrc == gateway:
            captured.append(pkt)

t = threading.Thread(target=listen_arp)
t.start()
time.sleep(0.5)
pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway)
sendp(pkt, iface=card, verbose=False)
t.join()

print("Card Wi-Fi:", card.name, "| IP:", card.ip)
if captured:
    rep = captured[0][ARP]
    vlan_info = f" (Dot1Q vlan={captured[0][Dot1Q].vlan})" if Dot1Q in captured[0] else ""
    print(f"ARP Reply{vlan_info}: IP={rep.psrc}, MAC={rep.hwsrc}")
else:
    print("No ARP reply on Wi-Fi 2")
