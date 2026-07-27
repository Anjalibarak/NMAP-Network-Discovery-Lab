# NMAP Network Discovery & Security Auditing Lab

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-green.svg)](https://www.python.org/)
[![Nmap Required](https://img.shields.io/badge/Nmap-7.90%2B-red.svg)](https://nmap.org/)
[![Security Education](https://img.shields.io/badge/Ethical_Hacking-Educational_Lab-orange.svg)](#educational-disclaimer)

A comprehensive, production-grade educational portfolio project demonstrating active network discovery, port scanning mechanics, service version enumeration, operating system fingerprinting, NSE script vulnerability auditing, scan automation, and XML parsing for executive report generation.

---

> ### EDUCATIONAL DISCLAIMER
> *This repository is intended strictly for educational purposes within a controlled and authorized laboratory environment. Perform network scanning only on systems you own or have explicit, documented permission to assess. The techniques demonstrated are for learning network discovery and security auditing and must never be used against unauthorized systems.*

---

## Table of Contents

- [Project Overview](#project-overview)
- [Learning Objectives](#learning-objectives)
- [Key Features](#key-features)
- [Technologies Used](#technologies-used)
- [Prerequisites & Nmap Installation](#prerequisites--nmap-installation)
- [Folder Structure](#folder-structure)
- [Usage Guide](#usage-guide)
  - [1. Interactive Scan Menu CLI](#1-interactive-scan-menu-cli)
  - [2. Multi-Stage Automated Auditor](#2-multi-stage-automated-auditor)
  - [3. XML Parser & Markdown Report Generator](#3-xml-parser--markdown-report-generator)
- [Example Commands](#example-commands)
- [Security Audit Workflow](#security-audit-workflow)
- [Screenshots Section](#screenshots-section)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [License](#license)

---

## Project Overview

In network security and penetration testing, active reconnaissance forms the critical initial phase of attack surface management. **NMAP Network Discovery & Security Auditing Lab** provides cybersecurity students, security analysts, and system administrators with a practical hands-on framework to master Nmap scanning methodologies, automate security audits, and generate professional reports suitable for enterprise environments.

The project combines detailed theoretical documentation (`docs/`), production-grade Python 3 automation scripts (`scripts/`), sample scan artifacts (`sample_scans/`), and an executive security report template (`reports/sample_security_report.md`).

---

## Learning Objectives

- Understand the lower-level mechanics of **TCP/IP handshakes**, ICMP probes, and raw socket flag manipulation.
- Master target specification syntax, port state classifications, and Nmap timing templates (`-T0` through `-T5`).
- Differentiate between **TCP Connect (`-sT`)**, **SYN Stealth (`-sS`)**, **UDP (`-sU`)**, and advanced stealth scans (**NULL, FIN, Xmas**).
- Utilize the **Nmap Scripting Engine (NSE)** to detect known CVEs and service misconfigurations safely.
- Develop custom Python utilities using `subprocess` and `xml.etree.ElementTree` to automate scans and translate raw XML outputs into actionable Markdown audit reports.

---

## Key Features

1. **Interactive Terminal CLI (`scripts/scan_menu.py`)**:
   - Menu-driven interface supporting 8 scan types (Ping discovery, SYN scan, Service ID, OS detection, Aggressive, NSE Vuln, Full Port scan).
   - Robust IP address and CIDR subnet validation (`ipaddress` module).
   - System dependency checking (`nmap` in system PATH).
   - Real-time terminal output streaming with colorized formatting.
   - Automatic generation of timestamped text (`.txt`) and XML (`.xml`) output logs.

2. **Multi-Stage Automated Auditor (`scripts/automated_scan.py`)**:
   - Phased audit pipeline executing Host Discovery -> Fast Port Scan -> Service/OS Detection -> NSE Vulnerability Check.
   - Command-line flags for target specification, timing template adjustment, and custom output directories.

3. **XML Log Parser & Markdown Report Generator (`scripts/xml_parser.py`)**:
   - Parses standard Nmap XML outputs (`-oX`).
   - Extracts host statuses, exposed ports, service products, OS predictions, and NSE script outputs.
   - Generates formatted Markdown security reports complete with risk matrices and automated remediation guidance.

4. **Comprehensive Educational Documentation (`docs/`)**:
   - In-depth guides covering network reconnaissance fundamentals, Nmap basics, scan mechanics, command switch cheat sheets, and strict Rules of Engagement (RoE).

---

## Technologies Used

- **Python 3.8+**: Standard library modules (`subprocess`, `argparse`, `xml.etree.ElementTree`, `ipaddress`, `datetime`, `shutil`).
- **Nmap 7.90+**: Core scanning engine and Nmap Scripting Engine (NSE).
- **Markdown / Mermaid**: Structured portfolio documentation and visual protocol diagrams.

---

## Prerequisites & Nmap Installation

### System Prerequisites
- Python 3.8 or higher installed.
- Administrative / Root privileges (Required for raw socket packet crafting during SYN stealth `-sS` and OS detection `-O` scans).

### How to Install Nmap

#### On Windows
1. Download the official GUI/CLI installer from [nmap.org/download.html](https://nmap.org/download.html).
2. Run the installer and ensure **Npcap** driver installation is checked (required for raw packet capture).
3. Ensure Nmap installation folder (e.g., `C:\Program Files (x86)\Nmap`) is added to your System `PATH` Environment Variable.
4. Verify installation in Command Prompt / PowerShell:
   ```powershell
   nmap --version
   ```

#### On Linux (Ubuntu / Debian)
```bash
sudo apt update
sudo apt install nmap -y
nmap --version
```

#### On macOS (via Homebrew)
```bash
brew install nmap
nmap --version
```

---

## Folder Structure

```
NMAP-Network-Discovery-Lab/
├── README.md                       # Master portfolio documentation & quickstart
├── LICENSE                         # MIT License with Educational Disclaimer
├── .gitignore                      # Python bytecode & scan artifact exclusion rules
├── docs/
│   ├── introduction.md             # What is Nmap, TCP/IP fundamentals, Cyber Kill Chain
│   ├── nmap_basics.md              # Target syntax, 6 port states, ping discovery
│   ├── scan_types.md               # SYN, TCP Connect, UDP, FIN/Xmas, Aggressive scans
│   ├── command_reference.md        # Categorized cheat sheet & CLI options catalog
│   └── ethical_guidelines.md       # Rules of Engagement, CFAA/GDPR compliance, RoE template
├── scripts/
│   ├── scan_menu.py                # Interactive CLI tool for multi-scan execution
│   ├── automated_scan.py           # Multi-stage automated network auditor script
│   └── xml_parser.py               # Nmap XML (-oX) parser to Markdown report generator
├── reports/
│   └── sample_security_report.md   # Executive security audit report based on lab scan
├── sample_scans/
│   ├── host_discovery.txt          # Sample output: Ping scan (-sn)
│   ├── service_scan.txt            # Sample output: Service & script scan (-sV -sC)
│   ├── os_detection.txt            # Sample output: OS fingerprinting (-O)
│   └── vulnerability_scan.txt     # Sample output: NSE Vuln scripts (--script vuln)
└── screenshots/
    └── README.md                   # Visual previews and terminal UI layout specs
```

---

## Usage Guide

### 1. Interactive Scan Menu CLI

Launch the interactive terminal tool to choose from predefined scan types:

```bash
python scripts/scan_menu.py
```

- Enter a target IP (e.g., `192.168.1.10` or `scanme.nmap.org`).
- Select your desired scan from options `1` through `8`.
- Results automatically save under `results/` as timestamped `.txt` and `.xml` files.

---

### 2. Multi-Stage Automated Auditor

Run a full multi-stage audit on an authorized target in non-interactive mode:

```bash
python scripts/automated_scan.py --target 192.168.1.10 --timing T3 --output-dir ./results
```

- **Stage 1**: Host discovery & ping check.
- **Stage 2**: Fast top 100 TCP port scan.
- **Stage 3**: Service version enumeration and OS detection.
- **Stage 4**: NSE script vulnerability assessment.

---

### 3. XML Parser & Markdown Report Generator

Parse any Nmap XML output log (`-oX`) to generate an executive security audit report in Markdown format:

```bash
python scripts/xml_parser.py -i results/stage3_services_os_20260727_120000.xml -o reports/generated_report.md
```

---

## Example Commands

Below are standard Nmap command variations demonstrated throughout this repository:

```bash
# 1. Host Discovery (Ping Scan on lab subnet)
nmap -sn 192.168.1.0/24

# 2. Fast TCP SYN Stealth Scan (Top 100 ports)
nmap -sS -F 192.168.1.10

# 3. Service Version & Default Script Enumeration
nmap -sV -sC -p 21,22,80,443,3306 192.168.1.10

# 4. OS Fingerprinting
nmap -O 192.168.1.10

# 5. Vulnerability Audit using NSE Scripts
nmap -sV --script vuln 192.168.1.10

# 6. Full Port Aggressive Scan with XML Log Output
nmap -A -p- -oX scan_results.xml 192.168.1.10
```

---

## Security Audit Workflow

```
 +-------------------------------------------------------+
 | 1. Authorization & Scope Verification                 |
 |    Check Rules of Engagement (RoE) & target IPs.      |
 +-------------------------------------------------------+
                             |
                             v
 +-------------------------------------------------------+
 | 2. Network Discovery & Host Reachability              |
 |    Execute Ping Scan (scripts/scan_menu.py -> Opt 1)  |
 +-------------------------------------------------------+
                             |
                             v
 +-------------------------------------------------------+
 | 3. Service & OS Fingerprinting                        |
 |    Execute Version Scan (scripts/automated_scan.py)   |
 +-------------------------------------------------------+
                             |
                             v
 +-------------------------------------------------------+
 | 4. Vulnerability Assessment                           |
 |    Run NSE Scripts (--script vuln)                        |
 +-------------------------------------------------------+
                             |
                             v
 +-------------------------------------------------------+
 | 5. Log Parsing & Executive Reporting                  |
 |    Run XML Parser (scripts/xml_parser.py -i scan.xml)  |
 +-------------------------------------------------------+
```

---

## Screenshots Section

For terminal previews and visual layout diagrams of the interactive menu, multi-stage auditor, and parsed Markdown reports, refer to [screenshots/README.md](screenshots/README.md).

---

## Learning Outcomes

Upon completing and reviewing this project, users will have gained:
- Practical proficiency in operating Nmap CLI across Windows, Linux, and macOS platforms.
- Deep comprehension of how TCP state flags correlate to Nmap port classifications (**Open**, **Closed**, **Filtered**).
- Experience constructing Python automation tools to integrate network scanners with report generators.
- A strong foundation in ethical cybersecurity assessment standards, legal boundaries, and executive reporting.

---

## Future Improvements

- [ ] Add HTML report template rendering via Jinja2 in `scripts/xml_parser.py`.
- [ ] Implement asynchronous scanning option (`python-nmap` or `asyncio`).
- [ ] Add JSON output exporter flag to `scripts/xml_parser.py`.
- [ ] Include network topology map visualizer (Graphviz DOT output integration).

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

> **Final Ethical Reminder**: *Perform network discovery and security auditing ONLY on infrastructure you own or have explicit written permission to test.*
