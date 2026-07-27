# Screenshots & Visual Demonstration Guide

This directory contains visual previews and mockups demonstrating the execution of the Nmap CLI menu, automated scanning scripts, and XML parsing reporting utilities.

---

## 1. Interactive CLI Scan Menu (`scripts/scan_menu.py`)

![Scan Menu Interface Placeholder](./menu_preview.png)

*Description*: Interactive terminal menu with colorized options (1–10), target input validation, and real-time Nmap command execution streaming.

```text
========================================================================
                      EDUCATIONAL LEGAL DISCLAIMER
========================================================================
This tool is strictly intended for educational purposes within a controlled
and authorized lab environment. Perform scans ONLY on systems you own or 
have explicit written authorization to test.
========================================================================

[✓] Nmap executable detected successfully.

--- NMAP SECURITY AUDITING MENU ---
1. Ping Scan                 (-sn)       - Host Discovery
2. TCP Connect Scan          (-sT)       - Basic TCP Scan
3. SYN Stealth Scan          (-sS)       - Half-Open (Admin/Root)
4. Service Detection         (-sV)       - Application Versions
5. OS Detection              (-O)        - Fingerprint OS
6. Aggressive Scan           (-A)        - Service, OS & Default NSE
7. Vulnerability Script Scan (--script vuln) - NSE Vuln Audit
8. Full Port Scan            (-p- -sV)   - All 65,535 Ports
9. View/Configure Results Directory
10. Exit
-----------------------------------

Select an option (1-10): 4
Enter Target IP Address or CIDR: 192.168.1.10
```

---

## 2. Multi-Stage Automated Audit (`scripts/automated_scan.py`)

![Automated Auditor Execution Placeholder](./automated_scan_preview.png)

*Description*: Sequential multi-stage network audit displaying real-time stage progress logging, command syntax construction, and timestamped file output creation.

```text
[*] Starting Automated Network Audit
[*] Target:             192.168.1.10
[*] Timing Template:    T3
[*] Output Directory:   C:\Users\...\results

[12:00:00] === STAGE 1: HOST DISCOVERY & PING AUDIT ===
[*] Command: nmap -sn -T3 192.168.1.10 -oN .../stage1.txt -oX .../stage1.xml
  | Nmap scan report for 192.168.1.10
  | Host is up (0.00045s latency).
[✓] Stage 1 completed successfully.
```

---

## 3. Nmap XML to Markdown Report Parser (`scripts/xml_parser.py`)

![XML Parser Report Preview Placeholder](./report_preview.png)

*Description*: Automated transformation of Nmap raw XML logs (`-oX`) into structured Markdown executive security reports containing host statistics, exposed service tables, and automated remediation guidance.
