# Ethical Guidelines & Rules of Engagement

> **EDUCATIONAL DISCLAIMER**  
> *This project is intended strictly for educational purposes within a controlled and authorized environment. Perform network scanning only on systems you own or have explicit permission to assess. The techniques demonstrated are for learning network discovery and security auditing and should not be used against unauthorized systems.*

---

## 1. Ethical Hacking Principles

Ethical hacking (or white-hat security auditing) relies on clear legal boundaries, explicit authorization, and a commitment to protecting confidentiality, integrity, and availability. Network scanning with Nmap provides deep insights into network topography, operating systems, running services, and potential vulnerabilities. However, without proper authorization, packet transmission can be illegal or cause inadvertent operational disruptions.

### Core Ethical Commitments
- **Authorized Scope Only**: Never scan IP addresses, hostnames, or subnets outside the approved Scope of Work (SoW).
- **Proactive Permission**: Always secure written approval signed by authorized system owners before executing any scan.
- **Do No Harm**: Avoid aggressive or high-frequency scanning timing (`-T4` or `-T5`) on fragile or legacy hardware in production environments.
- **Data Protection**: Store scan outputs, XML logs, and audit reports securely. Never disclose vulnerability details publicly without permission.

---

## 2. Legal Frameworks & Compliance

Unauthorized port scanning can violate multiple criminal and civil statutes globally:

| Region / Jurisdiction | Law / Regulation | Key Implication |
| :--- | :--- | :--- |
| **United States** | Computer Fraud and Abuse Act (CFAA - 18 U.S.C. § 1030) | Prohibits accessing protected computers without authorization. Port scanning without consent may be interpreted as unauthorized access attempt or intent. |
| **United Kingdom** | Computer Misuse Act 1990 | Outlaws unauthorized access to computer material and acts with intent to impair computer operations. |
| **European Union** | GDPR & Cybercrime Convention | Regulates processing of network address logs and prohibits unauthorized interception or interference with IT infrastructure. |
| **Global Enterprise** | PCI-DSS / ISO 27001 | Mandates regular internal and external vulnerability scanning, but strictly within approved assessment windows. |

---

## 3. Rules of Engagement (RoE) Template

Before conducting network discovery or security audits, cybersecurity professionals must establish a formal **Rules of Engagement (RoE)** document.

### Sample Assessment Scope Specification

```markdown
# Network Security Assessment Authorization Form

Date: YYYY-MM-DD
Assessor Name: [Security Analyst Name]
Client/Lab Organization: [Lab Environment Name]

1. AUTHORIZED TARGET SPECIFICATION:
   - Approved IP Subnet: 192.168.1.0/24 (Lab Environment Only)
   - Excluded Host IPs: 192.168.1.1 (Default Gateway / Core Router)

2. PERMITTED SCAN TYPES & TIMING:
   - Ping Discovery (-sn)
   - TCP SYN Stealth Scan (-sS)
   - Service & Version Enumeration (-sV)
   - Timing Template: -T3 (Normal)

3. RESTRICTION & PROHIBITIONS:
   - Denial of Service (DoS) script execution IS STRICTLY PROHIBITED.
   - Exploitation scripts (--script brute, exploit) are OUT OF SCOPE.

4. EMERGENCY CONTACT INFORMATION:
   - Lab Manager Contact: admin@lab.local | Phone: +1-555-0199
```

---

## 4. Controlled Testing Environments

To practice Nmap scanning legally, use dedicated lab setups:

1. **Local Virtual Machines**:
   - Set up **Metasploitable 2 / Metasploitable 3** on an isolated Host-Only hypervisor network (VirtualBox / VMware).
   - Configure **OWASP Juice Shop** or **VulnHub** images.
2. **Authorized Public Target**:
   - **`scanme.nmap.org`**: Provided officially by the Nmap Project for low-frequency learning scans.
   - *Rule for scanme.nmap.org*: Keep request rates low (1-2 scans per day max) and do not run aggressive vulnerability scripts.

---

## 5. Security Audit Authorization Checklist

- [ ] Written authorization document signed by asset owner.
- [ ] IP range verified via `ipaddress` check or `nslookup`/`dig`.
- [ ] Emergency contact details confirmed.
- [ ] Scan output path set to encrypted or access-restricted directory.
- [ ] Scope exclusions explicitly configured in Nmap command (`--exclude`).
