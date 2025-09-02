# 🛡️ Secure DNS Firewall

A **custom DNS resolver** that protects users by blocking access to malicious, phishing, and suspicious domains.  
It leverages **open-source threat intelligence data** to filter harmful sites and ensures safe browsing by only allowing trusted domains to resolve.  

---

## ✨ Features
- **Threat Blocking** – Prevents resolution of domains flagged as malicious.  
- **Custom Policies** – Define your own rules for blocking/allowing domains.  
- **Logging & Monitoring** – Records all blocked and allowed queries.  
- **Performance-Oriented** – Acts as a caching resolver to reduce latency.  
- **Extensible** – Can integrate new threat feeds and custom blocklists.  

---

## 📂 Project Structure
secure-dns/
│── resolver.py # Core DNS resolver with blocking logic
│── threatblockingresolver.py # Module for checking domains against blocklists
│── blocklists/ # Threat intelligence feeds / domain lists
│── logs/ # Logs of queries and blocked domains
│── tests/ # Test cases
│── requirements.txt # Dependencies
│── README.md # Documentation

yaml
Copy code

---

## 🛠️ Installation
Clone the repository and install required dependencies:

```bash
git clone https://github.com/your-username/secure-dns.git
cd secure-dns
pip install -r requirements.txt
