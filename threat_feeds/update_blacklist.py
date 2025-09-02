import requests
import csv
import re
from urllib.parse import urlparse

output_file = "blacklist.txt"
all_domains = set()

def extract_domain(url):
    try:
        parsed = urlparse(url)
        return parsed.hostname
    except:
        return None

# 1. URLhaus (TXT)
def fetch_urlhaus():
    print("Fetching from URLhaus...")
    url = "https://urlhaus.abuse.ch/downloads/text/"
    try:
        r = requests.get(url, timeout=10)
        for line in r.text.splitlines():
            if line.startswith("#") or not line.strip():
                continue
            domain = extract_domain(line)
            if domain:
                all_domains.add(domain.lower())
    except Exception as e:
        print(f"[!] URLhaus error: {e}")

# 2. PhishTank (CSV)
def fetch_phishtank():
    print("Fetching from PhishTank...")
    url = "https://data.phishtank.com/data/online-valid.csv"
    try:
        r = requests.get(url, timeout=10)
        decoded = r.content.decode('utf-8').splitlines()
        reader = csv.DictReader(decoded)
        for row in reader:
            domain = extract_domain(row["url"])
            if domain:
                all_domains.add(domain.lower())
    except Exception as e:
        print(f"[!] PhishTank error: {e}")

# 3. OpenPhish (TXT)
def fetch_openphish():
    print("Fetching from OpenPhish...")
    url = "https://openphish.com/feed.txt"
    try:
        r = requests.get(url, timeout=10)
        for line in r.text.splitlines():
            domain = extract_domain(line)
            if domain:
                all_domains.add(domain.lower())
    except Exception as e:
        print(f"[!] OpenPhish error: {e}")

# 4. Malware Domain List (hosts format)
def fetch_mdl():
    print("Fetching from MalwareDomainList...")
    url = "http://www.malwaredomainlist.com/hostslist/hosts.txt"
    try:
        r = requests.get(url, timeout=10)
        for line in r.text.splitlines():
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split()
            if len(parts) >= 2:
                all_domains.add(parts[1].lower())
    except Exception as e:
        print(f"[!] MalwareDomainList error: {e}")

# 5. CyberCrime Tracker (TXT)
def fetch_cybercrime_tracker():
    print("Fetching from CyberCrime Tracker...")
    url = "https://cybercrime-tracker.net/all.php"
    try:
        r = requests.get(url, timeout=10)
        for line in r.text.splitlines():
            domain = extract_domain(line)
            if domain:
                all_domains.add(domain.lower())
    except Exception as e:
        print(f"[!] CyberCrime Tracker error: {e}")

# ---- Run All ----
fetch_urlhaus()
fetch_phishtank()
fetch_openphish()
fetch_mdl()
fetch_cybercrime_tracker()

# ---- Save ----
with open(output_file, "w") as f:
    for domain in sorted(all_domains):
        f.write(domain + "\n")

print(f"✅ Done. {len(all_domains)} unique domains saved to {output_file}")
