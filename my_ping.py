from scapy.all import *
import sys


ip = str(sys.argv[1])
times = sys.argv[-1]


send_packet = IP(dst=ip) / ICMP(id= (1,times,1),type = "echo-request")
ans, unans = sr(send_packet, timeout=2, verbose=False)



print(f"Sending {times} packets to {ip} Received {len(ans)} reply packets)
