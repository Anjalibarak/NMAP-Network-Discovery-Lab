# Nmap Scan Types & Technical Mechanics

> **EDUCATIONAL DISCLAIMER**  
> *This project is intended strictly for educational purposes within a controlled and authorized environment. Perform network scanning only on systems you own or have explicit permission to assess. The techniques demonstrated are for learning network discovery and security auditing and should not be used against unauthorized systems.*

---

## 1. TCP SYN Stealth Scan (`-sS`)

Also known as **Half-Open Scanning**, TCP SYN scan is the default and most popular scan type in Nmap.

### Technical Packet Sequence
1. Scanner sends a `SYN` packet to the target port.
2. If port is **Open**: Target returns `SYN-ACK`.
3. Scanner immediately transmits a `RST` (Reset) packet to break the handshake before it completes.
4. If port is **Closed**: Target returns `RST`.

```
Scanner                                Target Port (Open)
  |                                           |
  | ------------ 1. TCP SYN --------------->  |
  | <----------- 2. TCP SYN-ACK ------------  |
  | ------------ 3. TCP RST ----------------> |  (Handshake teardown)
```

### Advantages & Considerations
- **Speed**: Does not open full TCP connections, saving resources.
- **Stealth**: Historical application logs (like Apache or SSH) only log completed TCP connections, rendering half-open scans invisible to simple application logging (though modern IDSs detect them).
- **Privilege Requirement**: Requires raw socket access (Root on Linux/macOS, Administrator/npcap on Windows).

---

## 2. TCP Connect Scan (`-sT`)

When raw packet privileges are unavailable (e.g., non-root users or environments lacking low-level network driver access), TCP Connect scan relies on the operating system's native `connect()` system call.

### Technical Packet Sequence
1. Scanner executes OS system call `connect(socket, target_ip, target_port)`.
2. OS sends `SYN` packet.
3. Target responds with `SYN-ACK`.
4. Scanner's OS automatically responds with `ACK`, completing the full 3-way handshake.
5. Scanner sends `FIN-ACK` or `RST` to terminate connection cleanly.

```
Scanner                                Target Port (Open)
  |                                           |
  | ------------ 1. TCP SYN --------------->  |
  | <----------- 2. TCP SYN-ACK ------------  |
  | ------------ 3. TCP ACK ----------------> | (Full Handshake Established)
  | ------------ 4. TCP FIN-ACK -----------> |
```

### Advantages & Considerations
- **No Special Privileges Required**: Can be executed by standard unprivileged users.
- **Slower & Louder**: Takes longer and leaves full connection logs in server application journals.

---

## 3. UDP Scan (`-sU`)

While TCP powers connection-oriented protocols (HTTP, SSH, SMTP), User Datagram Protocol (UDP) powers critical services like DNS (53), DHCP (67/68), SNMP (161), and NTP (123).

### Technical Packet Sequence
1. Scanner transmits a service-specific or empty UDP packet to target port.
2. If target port is **Closed**: Target OS returns an **ICMP Port Unreachable (Type 3, Code 3)** packet.
3. If target port is **Open or Filtered**: No response is returned (or a service payload response is returned).

```
Scanner                                Target Port (Closed)
  |                                           |
  | ------------ 1. UDP Packet ------------>  |
  | <--- 2. ICMP Port Unreachable (T3/C3) --  |
```

### Challenges
- **Rate Limiting**: Operating systems strictly rate-limit ICMP error responses (e.g., Linux limits ICMP response rate to 1 per second), making full UDP scans significantly slower than TCP scans.

---

## 4. Advanced Stealth Scans (NULL, FIN, Xmas)

These scan types exploit subtle details in RFC 793 (the TCP specification) to bypass stateless firewalls and packet filters.

According to RFC 793, if a closed port receives a TCP packet lacking `SYN`, `ACK`, or `RST` flags, the closed port **must** respond with a `RST`. Open ports, however, **must discard** the packet silently.

| Scan Type | Switch | Flags Set | Response from Open Port | Response from Closed Port |
| :--- | :--- | :--- | :--- | :--- |
| **NULL Scan** | `-sN` | None (0) | No Response (`Open\|Filtered`) | `RST` |
| **FIN Scan** | `-sF` | `FIN` | No Response (`Open\|Filtered`) | `RST` |
| **Xmas Scan** | `-sX` | `FIN`, `PSH`, `URG` ("Lit up like a tree") | No Response (`Open\|Filtered`) | `RST` |

---

## 5. Aggressive Scan Template (`-A`)

The `-A` flag is a convenient macro switch combining four high-value security auditing capabilities into one command:

```
nmap -A <target>
  |
  |-- Enables OS Detection (-O)
  |-- Enables Service & Version Detection (-sV)
  |-- Enables Default Script Scanning (-sC)
  |-- Enables Traceroute (--traceroute)
```
