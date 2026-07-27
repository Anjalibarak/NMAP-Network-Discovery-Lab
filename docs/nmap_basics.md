# Nmap Basics, Target Specification & Port States

> **EDUCATIONAL DISCLAIMER**  
> *This project is intended strictly for educational purposes within a controlled and authorized environment. Perform network scanning only on systems you own or have explicit permission to assess. The techniques demonstrated are for learning network discovery and security auditing and should not be used against unauthorized systems.*

---

## 1. Target Specification Formats

Nmap supports flexible syntax for specifying target hostnames, IP addresses, subnets, and host lists.

### Common Syntax Examples

| Syntax Format | Command Example | Description |
| :--- | :--- | :--- |
| **Single Host IP** | `nmap 192.168.1.100` | Scans target IP address `192.168.1.100`. |
| **Single Domain Name** | `nmap scanme.nmap.org` | Resolves FQDN via DNS and scans the target IP address. |
| **IP Address Range** | `nmap 192.168.1.1-50` | Scans sequential IP addresses from `.1` to `.50`. |
| **CIDR Notation** | `nmap 192.168.1.0/24` | Scans entire Class C subnet (256 addresses). |
| **Multiple Subnets** | `nmap 10.0.0.0/24 192.168.1.0/24` | Scans multiple CIDR subnets in sequence. |
| **Input File Target List** | `nmap -iL targets.txt` | Reads host targets from line-delimited text file. |
| **Excluded Target IP** | `nmap 192.168.1.0/24 --exclude 192.168.1.1` | Excludes specific core system from target subnet. |

---

## 2. Port State Definitions

When Nmap scans a target port, it assigns one of six distinct states based on the response received:

```
                  +--------------------------------+
                  |  Target Port Probe Transmitted |
                  +--------------------------------+
                                  |
         +------------------------+------------------------+
         |                        |                        |
  [SYN-ACK Received]       [RST Received]         [No Response / ICMP Error]
         |                        |                        |
         v                        v                        v
    +---------+              +----------+             +------------+
    |  OPEN   |              |  CLOSED  |             |  FILTERED  |
    +---------+              +----------+             +------------+
```

### 1. Open
- **Behavior**: An application on the target system is actively accepting TCP connections, UDP datagrams, or SCTP associations on this port.
- **Auditor Insight**: Primary interest for security assessment; indicates exposed application service surface.

### 2. Closed
- **Behavior**: Port is accessible (receives packets), but no application is listening. Closed TCP ports respond with a TCP `RST` (Reset) packet.
- **Auditor Insight**: Confirms target host is online and reachable through firewalls.

### 3. Filtered
- **Behavior**: Nmap cannot determine if the port is open because firewalls, network filters, or router ACLs block probe packets or responses.
- **Auditor Insight**: Indicates protective firewalls are active. Scans may slow down due to retry timeouts.

### 4. Unfiltered
- **Behavior**: Port is accessible, but Nmap cannot determine whether it is open or closed. (Occurs primarily during ACK scans `-sA`).
- **Auditor Insight**: Used to map firewall rule sets and determine stateful vs stateless packet filtering.

### 5. Open | Filtered
- **Behavior**: Nmap cannot distinguish between an open port and a filtered port (common in UDP scans `-sU` or NULL/FIN/Xmas scans).

### 6. Closed | Filtered
- **Behavior**: Used only when Nmap cannot determine whether a port is closed or filtered (e.g., Idle scan `-sI`).

---

## 3. Host Discovery Techniques (Ping Scanning)

Before wasting time scanning 1,000 ports on offline hosts, host discovery identifies active systems.

### Primary Host Discovery Options
- **`-sn` (No Port Scan / Ping Scan)**: Performs host discovery only, skipping port scanning.
- **`-PE`, `-PP`, `-PM` (ICMP Probes)**:
  - `-PE`: ICMP Echo Request.
  - `-PP`: ICMP Timestamp Request.
  - `-PM`: ICMP Address Mask Request.
- **`-PS [port list]` (TCP SYN Ping)**: Sends TCP SYN packets to specified ports (default 80). If host responds with SYN-ACK or RST, host is live.
- **`-PA [port list]` (TCP ACK Ping)**: Sends TCP ACK packets to specified ports (default 80). Useful for bypassing simple stateless firewalls.
- **`-PR` (ARP Ping)**: Used automatically when scanning local Ethernet networks. Unbelievably fast and unblockable by software firewalls on local subnet.
