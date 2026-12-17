from scapy.all import *
import sys

if not len(sys.argv) == 3:
    print("Enter only the destination ip and the amount of packets to send!")
elif not sys.argv[-1].isdigit():
    print("Enter an integer for amount of packets to send!")
else:

    ip = sys.argv[1]
    times = int(sys.argv[-1])

    send_packet = IP(dst=ip) / ICMP(id= (1,times,1),type = "echo-request")
    ans, unans = sr(send_packet, timeout=2, verbose=False)

    print(f"Sending {times} packets to {ip} Received {len(ans)} reply packets")
