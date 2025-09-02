from dnslib.server import DNSServer
from resolver import ThreatBlockingResolver

BLOCKLIST_PATH = "../threat_feeds/blacklist.txt"
LISTEN_ADDRESS = "127.0.0.1"
LISTEN_PORT = 53  # Use 5353 for non-admin testing

if __name__ == "__main__":
    print("[*] Starting Secure DNS Server...")
    resolver = ThreatBlockingResolver(BLOCKLIST_PATH)

    udp_server = DNSServer(resolver, port=LISTEN_PORT, address=LISTEN_ADDRESS)
    tcp_server = DNSServer(resolver, port=LISTEN_PORT, address=LISTEN_ADDRESS, tcp=True)

    try:
        udp_server.start_thread()
        tcp_server.start_thread()
        print(f"[+] DNS Server running at {LISTEN_ADDRESS}:{LISTEN_PORT}")
        print("[*] Press Ctrl+C to stop.")
        while True:
            pass  # Keep the server running
    except KeyboardInterrupt:
        print("\n[!] Server stopped by user.")
