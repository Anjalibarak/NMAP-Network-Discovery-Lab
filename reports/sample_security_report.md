# Security Audit & Network Discovery Report

> **EDUCATIONAL DISCLAIMER**  
> *This document is a sample cybersecurity audit report produced within a controlled laboratory environment for educational purposes. All IP addresses, hostnames, and findings represent simulated lab targets (`192.168.1.0/24`). Perform network scanning and security assessments strictly on systems you own or have explicit authorization to evaluate.*

---

## Executive Summary

During July 2026, an authorized network security discovery and vulnerability audit was performed on target subnets within the laboratory assessment environment (`192.168.1.0/24`). The objective of this evaluation was to map the exposed network surface, enumerate running services and operating system architectures, identify security misconfigurations, and provide actionable remediation guidance.

The audit revealed **4 active host systems**. Security analysis identified critical unencrypted legacy protocols, anonymous file system access, and vulnerable service versions (including vsftpd 2.3.4 and unpatched SMBv1 configurations). Prompt remediation is required to close high-priority risk vectors.

---

## Scope of Assessment

The assessment was restricted strictly to the following authorized target specifications:

- **Approved Target Subnet**: `192.168.1.0/24`
- **Primary Target IP**: `192.168.1.10` (Lab Linux Application Server)
- **Excluded Systems**: `192.168.1.1` (Default Gateway Core Router - Host Discovery Only)
- **Assessment Windows**: 2026-07-27 (Off-peak laboratory testing hours)

---

## Assessment Methodology

The security assessment followed a structured four-stage methodology aligned with PTES (Penetration Testing Execution Standard) and NIST SP 800-115 guidelines:

```
+---------------------+     +----------------------+     +---------------------+     +--------------------+
| 1. Host Discovery   | --> | 2. Port Enumeration  | --> | 3. Service/OS ID    | --> | 4. NSE Audit       |
|    nmap -sn          |     |    nmap -sT / -sS    |     |    nmap -sV -O      |     |    --script vuln   |
+---------------------+     +----------------------+     +---------------------+     +--------------------+
```

1. **Host Discovery**: Verified reachable hosts using ARP and ICMP probes without triggering firewall drops (`-sn`).
2. **Port Scanning**: Conducted full TCP port scanning to identify listening ports and active sockets.
3. **Service & Version Fingerprinting**: Queried exposed application banners to determine service names, products, and exact version builds (`-sV -O`).
4. **NSE Script Vulnerability Audit**: Executed safe Nmap Scripting Engine (NSE) vulnerability checks to detect known CVEs and misconfigurations (`--script vuln`).

---

## Technical Findings & Exposed Services

### Target Host Summary: `192.168.1.10` (Ubuntu Linux 22.04 LTS)

| Port | Protocol | State | Service Name | Version / Product Details | Risk Level |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `21` | TCP | Open | FTP | vsftpd 2.3.4 (Anonymous Login Allowed) | **CRITICAL** |
| `22` | TCP | Open | SSH | OpenSSH 8.9p1 Ubuntu (Protocol 2.0) | **LOW** |
| `80` | TCP | Open | HTTP | Apache httpd 2.4.52 (Ubuntu) | **MEDIUM** |
| `443` | TCP | Open | HTTPS | Apache httpd 2.4.52 (Self-Signed TLS) | **LOW** |
| `445` | TCP | Open | SMB | Microsoft-DS (SMBv1 Enabled) | **HIGH** |
| `3306` | TCP | Open | MySQL | MySQL 8.0.32-0ubuntu0.22.04.2 | **MEDIUM** |

---

## Detailed Vulnerability Risk Analysis

### 1. [CRITICAL] VSFTPD v2.3.4 Backdoor Exposure (CVE-2011-2523)
- **Vulnerability Description**: Port 21 is running vsftpd version 2.3.4, which contains a historical backdoor. Additionally, anonymous FTP access (`ftp-anon`) is enabled.
- **Impact**: Unauthenticated attackers can trigger a root shell bound to port 6200 or upload malicious files anonymously.
- **Remediation**: Immediately upgrade `vsftpd` to the latest package version via APT or replace with secure SFTP over SSH. Disable anonymous write access.

### 2. [HIGH] SMBv1 Protocol Enabled & MS17-010 Risk (CVE-2017-0144)
- **Vulnerability Description**: Port 445 accepts legacy SMBv1 connections susceptible to Remote Code Execution (EternalBlue class vulnerabilities).
- **Impact**: Unauthenticated network attackers can execute arbitrary code with SYSTEM privileges across the network segment.
- **Remediation**: Disable SMBv1 across all endpoints via registry/group policy (`Set-SMBServerConfiguration -EnableSMB1Protocol $false`) and enforce SMB signing.

### 3. [MEDIUM] Unencrypted Cleartext HTTP Service Exposed (Port 80)
- **Vulnerability Description**: Web server accepts HTTP requests without automatic redirection to secure HTTPS (Port 443). Furthermore, web directory enumeration (`http-enum`) revealed an exposed `/admin/` interface.
- **Impact**: Session tokens and credentials transmitted over HTTP can be intercepted via Man-in-the-Middle (MitM) packet sniffing.
- **Remediation**: Implement mandatory HTTP-to-HTTPS 301 redirects and restrict `/admin/` access to authorized management IP subnets.

---

## Risk Assessment Matrix

| Risk Level | Impact | Likelihood | Action Required |
| :--- | :--- | :--- | :--- |
| **Critical** | System Takeover | High | Immediate emergency patch/remediation within 24 hours. |
| **High** | Remote Code Execution | Medium | Priority remediation within 7 business days. |
| **Medium** | Credential Interception | Medium | Scheduled maintenance window remediation within 30 days. |
| **Low** | Information Disclosure | Low | Address during routine maintenance cycles. |

---

## Actionable Remediation Roadmap

1. **Short-Term Actions (Immediate)**:
   - Shutdown legacy vsftpd 2.3.4 service on `192.168.1.10`.
   - Disable SMBv1 protocol globally.
2. **Medium-Term Actions (1-2 Weeks)**:
   - Configure HTTPS enforcement with valid TLS certificates for Apache web services.
   - Restrict MySQL database (Port 3306) listener to `127.0.0.1` local interface instead of binding to `0.0.0.0`.
3. **Long-Term Actions (Ongoing)**:
   - Integrate automated monthly Nmap XML scans into internal vulnerability management pipelines using `scripts/automated_scan.py` and `scripts/xml_parser.py`.

---

## Conclusion

The security assessment successfully mapped target network assets and identified critical service vulnerabilities. By executing the recommendations outlined in the remediation roadmap, the organization can eliminate high-risk entry points, harden exposed services, and maintain a robust defense posture.
