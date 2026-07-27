# Nmap Command Reference & Cheat Sheet

> **EDUCATIONAL DISCLAIMER**  
> *This project is intended strictly for educational purposes within a controlled and authorized environment. Perform network scanning only on systems you own or have explicit permission to assess. The techniques demonstrated are for learning network discovery and security auditing and should not be used against unauthorized systems.*

---

## 1. Host Discovery Commands

```bash
# Disable port scanning; perform host discovery only
nmap -sn 192.168.1.0/24

# Discovery via ICMP Echo Request
nmap -sn -PE 192.168.1.100

# Discovery via TCP SYN Ping on ports 22, 80, 443
nmap -sn -PS22,80,443 192.168.1.0/24

# ARP ping discovery (Local LAN default)
nmap -sn -PR 192.168.1.0/24
```

---

## 2. Port Scan Techniques

```bash
# TCP SYN Stealth Scan (Default with root/admin)
nmap -sS 192.168.1.100

# TCP Connect Scan (Unprivileged user mode)
nmap -sT 192.168.1.100

# UDP Port Scan
nmap -sU 192.168.1.100

# NULL, FIN, and Xmas Stealth Scans
nmap -sN 192.168.1.100
nmap -sF 192.168.1.100
nmap -sX 192.168.1.100

# TCP ACK Scan (Firewall rule set mapping)
nmap -sA 192.168.1.100
```

---

## 3. Port Selection Switches

```bash
# Scan specific single port
nmap -p 80 192.168.1.100

# Scan multiple specific ports
nmap -p 22,80,443,8080 192.168.1.100

# Scan port range
nmap -p 1-1024 192.168.1.100

# Scan ALL 65,535 TCP ports
nmap -p- 192.168.1.100

# Fast scan mode (Top 100 most common ports)
nmap -F 192.168.1.100

# Scan Top N ports
nmap --top-ports 500 192.168.1.100
```

---

## 4. Service & Version Detection

```bash
# Detect service versions on open ports
nmap -sV 192.168.1.100

# Set intensity level for version detection (0 to 9)
nmap -sV --version-intensity 7 192.168.1.100

# Light version detection (Faster)
nmap -sV --version-light 192.168.1.100

# Enable OS Fingerprinting
nmap -O 192.168.1.100
```

---

## 5. Nmap Scripting Engine (NSE)

```bash
# Run default script checks
nmap -sC 192.168.1.100

# Run vulnerability assessment scripts
nmap --script vuln 192.168.1.100

# Run specific script by name (e.g., http-title)
nmap --script http-title 192.168.1.100

# Run script categories with arguments
nmap --script "safe or default" 192.168.1.100
```

---

## 6. Timing & Performance Options

Nmap provides six timing templates to adjust aggressiveness and speed (`-T0` to `-T5`):

| Template | Alias | Description / Ideal Use Case |
| :--- | :--- | :--- |
| **`-T0`** | Paranoid | Extremely slow; designed to evade intrusion detection systems (IDS). |
| **`-T1`** | Sneaky | Slow timing; reduces network footprint. |
| **`-T2`** | Polite | Slows down scan to prevent overloading fragile network devices. |
| **`-T3`** | Normal | Default Nmap timing template; reliable for standard networks. |
| **`-T4`** | Aggressive | Faster timing; assumes fast and reliable modern networks. |
| **`-T5`** | Insane | Ultra-fast scan; risks dropping packets or causing inaccurate results. |

---

## 7. Output Format Options

```bash
# Standard interactive text output saved to file
nmap -oN output.txt 192.168.1.100

# XML formatted log (Required for script parsing & reporting)
nmap -oX output.xml 192.168.1.100

# Grepable output format
nmap -oG output.gnmap 192.168.1.100

# ALL formats combined (-oN, -oX, -oG simultaneously)
nmap -oA target_results 192.168.1.100
```
