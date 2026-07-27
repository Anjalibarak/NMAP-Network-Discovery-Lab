# Introduction to Nmap & Network Reconnaissance

> **EDUCATIONAL DISCLAIMER**  
> *This project is intended strictly for educational purposes within a controlled and authorized environment. Perform network scanning only on systems you own or have explicit permission to assess. The techniques demonstrated are for learning network discovery and security auditing and should not be used against unauthorized systems.*

---

## 1. What is Nmap?

**Nmap** (Network Mapper) is an open-source security tool designed for network discovery, port scanning, and security auditing. Originally created by Gordon "Fyodor" Lyon in 1997, Nmap uses raw IP packets in novel ways to determine:
- What hosts are available on the network (Host Discovery).
- What services (application name and version) those hosts are offering (Service Enumeration).
- What operating systems (and OS versions) they are running (OS Detection).
- What packet filters/firewalls are in use (Firewall Auditing).
- Potential vulnerabilities via the Nmap Scripting Engine (NSE).

---

## 2. Network Reconnaissance & The Cyber Kill Chain

Reconnaissance is the initial phase of any security assessment or penetration testing lifecycle (Phase 1 of Lockheed Martin's Cyber Kill Chain). It allows security auditors to build a detailed map of the target attack surface without directly exploiting systems.

```
+------------------+     +------------------+     +-------------------+
|  Passive Recon   | --> |   Active Recon   | --> | Security Auditing |
| (OSINT, DNS, IP) |     |  (Nmap Discovery)|     |  (NSE, Vuln Scan) |
+------------------+     +------------------+     +-------------------+
```

### Active vs. Passive Reconnaissance
- **Passive Reconnaissance**: Gathering information without interacting directly with target systems (e.g., DNS WHOIS lookups, public certificate transparency logs, Shodan).
- **Active Reconnaissance**: Sending network probes directly to target IP addresses to elicit responses (e.g., Nmap ping scans, port scans, service version detection).

---

## 3. TCP/IP Fundamentals for Scanning

To understand Nmap scans, one must master the lower-level operation of the Transmission Control Protocol (TCP) and Internet Control Protocol (ICMP).

### The TCP Three-Way Handshake
TCP connection establishment relies on flags set in the TCP header (`SYN`, `ACK`, `FIN`, `RST`, `PSH`, `URG`).

```
  Client (Scanner)                               Server (Target)
         |                                              |
         | -------------- 1. SYN Packet --------------> |
         |                                              |
         | <----------- 2. SYN-ACK Packet ------------- |
         |                                              |
         | -------------- 3. ACK Packet --------------> |
         |                                              |
     [Connection Established - Ready for Data Transmission]
```

1. **SYN (Synchronize)**: Client sends a TCP segment with `SYN=1` and an initial Sequence Number (ISN).
2. **SYN-ACK (Synchronize-Acknowledge)**: If the target port is open, the server responds with `SYN=1`, `ACK=1`, acknowledging the client's ISN and presenting its own.
3. **ACK (Acknowledge)**: Client responds with `ACK=1`, establishing an active stream connection.

---

## 4. IP Layer Protocols & Packet Structures

Nmap interacts across multiple TCP/IP layers:

| Layer | Protocol | Nmap Role |
| :--- | :--- | :--- |
| **Application (L7)** | HTTP, SSH, FTP, SMB, DNS | Service detection (`-sV`) and NSE scripts (`-sC`). |
| **Transport (L4)** | TCP, UDP | Port state determination via SYN, ACK, UDP probe responses. |
| **Network (L3)** | IP, ICMP | Host discovery via ICMP Echo Request (`-PE`), timestamp (`-PP`), netmask (`-PM`). |
| **Data Link (L2)** | ARP, Ethernet | Local subnet discovery via ARP requests (`-PR`). |

---

## 5. Architectural Overview of Security Auditing with Nmap

In a enterprise audit, Nmap provides structured scan logs (`-oX` XML format) that feed directly into SIEM systems, vulnerability managers, or custom automation scripts (such as `scripts/xml_parser.py` in this repository).

```
   +------------------+
   |   Nmap Scanner   |
   +------------------+
            |
            |-- (Outputs raw XML log: scan_results.xml)
            v
   +------------------+
   |  xml_parser.py   |  (Python Parser Script)
   +------------------+
            |
            |-- (Generates Markdown Audit Report)
            v
   +------------------+
   | Security Report  |  (sample_security_report.md)
   +------------------+
```
