from scapy.all import *

send_packet = IP(dst="www.google.com") / ICMP(id= (8,9),type = "echo-request")
ans, unans = sr(send_packet, timeout=2, verbose=False)

if ans:
    for i in ans:
        print("the response's id: ",i[1][ICMP].id)