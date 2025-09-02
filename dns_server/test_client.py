# test_client.py
from dnslib import DNSRecord
import socket

domain = "badexample.com"
q = DNSRecord.question(domain)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(2)

try:
    sock.sendto(q.pack(), ("127.0.0.1", 5353))
    data, _ = sock.recvfrom(1024)
    reply = DNSRecord.parse(data)
    print(f"[+] Response for {domain}:")
    print(reply)
except Exception as e:
    print(f"[!] Error: {e}")
finally:
    sock.close()
