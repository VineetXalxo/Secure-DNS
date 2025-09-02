from dnslib import DNSRecord, QTYPE, RR, A
import socket
import logging
import os

class ThreatBlockingResolver:
    def __init__(self, blocklist_path):
        self.blocklist_path = blocklist_path
        self.load_blocklist()

        # Setup logging
        log_dir = "../logs"
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, "dns_queries.log")

        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format="%(asctime)s [%(levelname)s] %(message)s"
        )

    def load_blocklist(self):
        try:
            with open(self.blocklist_path, 'r') as f:
                self.blocked_domains = set(
                    line.strip().lower() for line in f if line.strip() and not line.startswith("#")
                )
        except FileNotFoundError:
            print("[!] Blocklist file not found.")
            self.blocked_domains = set()

    def is_blocked(self, qname):
        domain = str(qname).lower().rstrip('.')
        for blocked in self.blocked_domains:
            if domain == blocked or domain.endswith(f".{blocked}"):
                return True
        return False

    def resolve(self, request, handler):
        qname = str(request.q.qname).strip(".").lower()
        print(f"[QUERY] {qname}")

        if self.is_blocked(qname):
            print(f"[BLOCKED] {qname}")
            logging.info(f"BLOCKED - {qname}")
            reply = request.reply()
            reply.header.rcode = 3  # NXDOMAIN
            return reply

        try:
            result = socket.gethostbyname(qname)
            print(f"[ALLOWED] {qname} -> {result}")
            logging.info(f"ALLOWED - {qname} -> {result}")
            reply = request.reply()
            reply.add_answer(RR(qname, QTYPE.A, rdata=A(result), ttl=60))
            return reply
        except Exception as e:
            print(f"[ERROR] Failed to resolve {qname}: {e}")
            logging.error(f"ERROR - {qname} - {e}")
            return request.reply()
