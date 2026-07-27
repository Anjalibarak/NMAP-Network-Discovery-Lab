# Automated Nmap Security Audit Report

> **EDUCATIONAL LAB REPORT**  
> *This report was generated automatically from parsed Nmap XML scan logs (`-oX`) within a controlled educational assessment environment.*

---

## 1. Scan Metadata & Scope Summary

| Audit Field | Detail |
| :--- | :--- |
| **Nmap Version** | 7.95 |
| **Execution Arguments** | `nmap -sV -O -T3 -oN C:\\Users\\anjal\\.gemini\\antigravity\\scratch\\NMAP-Network-Discovery-Lab\\results\\stage3_services_os_20260727_200736.txt -oX C:\\Users\\anjal\\.gemini\\antigravity\\scratch\\NMAP-Network-Discovery-Lab\\results\\stage3_services_os_20260727_200736.xml scanme.nmap.org` |
| **Assessment Date** | 2026-07-27 20:07:36 |
| **Total Hosts Scanned** | 1 |
| **Active Hosts (UP)** | 1 |
| **Offline Hosts (DOWN)** | 0 |

---

## 2. Host Discovery & Findings

### Target Host: `45.33.32.156` (UP)
- **Hostnames**: scanme.nmap.org, scanme.nmap.org
- **MAC Address**: `N/A` (N/A)
- **Primary Operating System Match**: Linux 5.4 (Confidence: 100%)

#### Exposed Services & Port Matrix

| Port | Protocol | State | Service Name | Version & Product Information |
| :--- | :--- | :--- | :--- | :--- |
| `22` | TCP | `open` | **ssh** | OpenSSH 6.6.1p1 Ubuntu 2ubuntu2.13 (Ubuntu Linux; protocol 2.0) |
| `80` | TCP | `open` | **http** | Apache httpd 2.4.7 ((Ubuntu)) |
| `9929` | TCP | `open` | **nping-echo** | Nping echo |
| `31337` | TCP | `open` | **tcpwrapped** | Version Undetected |

---

## 3. Automated Risk Assessment & Recommendations

- **Unencrypted HTTP (Port 80)**: Web traffic is unencrypted. Implement TLS/SSL certificates and enforce HTTP to HTTPS redirection (Port 443).

## 4. Conclusion

Network discovery and port enumeration provide the baseline surface visibility necessary to harden enterprise systems. Regular automated scanning paired with XML report parsing ensures exposed services are identified and remediated before unauthorized exploitation.
