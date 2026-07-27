#!/usr/bin/env python3
"""
Nmap Interactive Scan Menu CLI Tool
====================================
Educational Network Discovery & Security Auditing Suite

Description:
    Provides an interactive menu for conducting authorized network scanning operations.
    Validates IP/CIDR inputs, checks for system dependencies, constructs exact Nmap CLI
    commands using subprocess, streams live output, and records timestamped log files.

Usage:
    python scan_menu.py

Requirements:
    - Python 3.8+
    - Nmap binary installed and accessible in system PATH.

Disclaimer:
    This tool is strictly for educational purposes within authorized laboratory
    environments. Network scanning without explicit permission is illegal.
"""

import sys
import os
import shutil
import subprocess
import ipaddress
from datetime import datetime
from typing import Optional, Tuple


# Terminal ANSI Color Codes for enhanced visual formatting
class Colors:
    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKCYAN = "\033[96m"
    OKGREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"


DISCLAIMER = f"""
{Colors.WARNING}{Colors.BOLD}========================================================================
                      EDUCATIONAL LEGAL DISCLAIMER
========================================================================
This tool is strictly intended for educational purposes within a controlled
and authorized lab environment. Perform scans ONLY on systems you own or 
have explicit written authorization to test. Unauthorized port scanning 
may violate regional computer crime legislation (e.g., CFAA, CMA).
========================================================================{Colors.ENDC}
"""


def check_nmap_installed() -> bool:
    """
    Verifies whether the 'nmap' executable is available in the system PATH.

    Returns:
        bool: True if nmap is found, False otherwise.
    """
    return shutil.which("nmap") is not None


def validate_target(target_str: str) -> bool:
    """
    Validates whether the provided target string is a valid IPv4/IPv6 address,
    CIDR network notation, or acceptable hostname ('scanme.nmap.org' or 'localhost').

    Args:
        target_str (str): The IP, CIDR, or hostname string entered by user.

    Returns:
        bool: True if valid target specification, False otherwise.
    """
    target_str = target_str.strip()
    if not target_str:
        return False

    # Allowed safe hostnames for testing
    if target_str.lower() in ["localhost", "127.0.0.1", "scanme.nmap.org"]:
        return True

    # Try parsing as single IP address
    try:
        ipaddress.ip_address(target_str)
        return True
    except ValueError:
        pass

    # Try parsing as CIDR subnet (e.g., 192.168.1.0/24)
    try:
        ipaddress.ip_network(target_str, strict=False)
        return True
    except ValueError:
        pass

    return False


def display_menu() -> None:
    """Prints the main selection menu to standard output."""
    print(f"\n{Colors.OKCYAN}{Colors.BOLD}--- NMAP SECURITY AUDITING MENU ---{Colors.ENDC}")
    print(f"1. {Colors.OKGREEN}Ping Scan{Colors.ENDC}                 (-sn)       - Host Discovery")
    print(f"2. {Colors.OKGREEN}TCP Connect Scan{Colors.ENDC}          (-sT)       - Basic TCP Scan")
    print(f"3. {Colors.OKGREEN}SYN Stealth Scan{Colors.ENDC}          (-sS)       - Half-Open (Admin/Root)")
    print(f"4. {Colors.OKGREEN}Service Detection{Colors.ENDC}         (-sV)       - Application Versions")
    print(f"5. {Colors.OKGREEN}OS Detection{Colors.ENDC}              (-O)        - Fingerprint OS")
    print(f"6. {Colors.OKGREEN}Aggressive Scan{Colors.ENDC}           (-A)        - Service, OS & Default NSE")
    print(f"7. {Colors.OKGREEN}Vulnerability Script Scan{Colors.ENDC} (--script vuln) - NSE Vuln Audit")
    print(f"8. {Colors.OKGREEN}Full Port Scan{Colors.ENDC}            (-p- -sV)   - All 65,535 Ports")
    print(f"9. {Colors.OKBLUE}View/Configure Results Directory{Colors.ENDC}")
    print(f"10. {Colors.FAIL}Exit{Colors.ENDC}")
    print(f"{Colors.OKCYAN}-----------------------------------{Colors.ENDC}")


def get_scan_command(choice: str, target: str) -> Optional[Tuple[str, list]]:
    """
    Maps menu choices to specific Nmap flags and builds executable CLI argument list.

    Args:
        choice (str): Menu option selected by user ('1' to '8').
        target (str): Validated target IP or subnet.

    Returns:
        Optional[Tuple[str, list]]: Pair of (Scan Description, Command List).
    """
    mapping = {
        "1": ("Ping_Host_Discovery", ["nmap", "-sn", target]),
        "2": ("TCP_Connect_Scan", ["nmap", "-sT", "-F", target]),
        "3": ("SYN_Stealth_Scan", ["nmap", "-sS", "-F", target]),
        "4": ("Service_Detection", ["nmap", "-sV", target]),
        "5": ("OS_Detection", ["nmap", "-O", target]),
        "6": ("Aggressive_Scan", ["nmap", "-A", target]),
        "7": ("Vulnerability_Script_Scan", ["nmap", "-sV", "--script", "vuln", target]),
        "8": ("Full_Port_Scan", ["nmap", "-p-", "-sV", target]),
    }
    return mapping.get(choice)


def execute_scan(scan_name: str, cmd_list: list, results_dir: str) -> None:
    """
    Executes Nmap via subprocess, streams terminal output in real-time,
    and writes timestamped text (-oN) and XML (-oX) log files.

    Args:
        scan_name (str): Label for output filename prefix.
        cmd_list (list): Nmap command array for subprocess.
        results_dir (str): Destination folder for output files.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs(results_dir, exist_ok=True)

    txt_file = os.path.join(results_dir, f"{scan_name}_{timestamp}.txt")
    xml_file = os.path.join(results_dir, f"{scan_name}_{timestamp}.xml")

    # Add output flags to Nmap command
    full_cmd = cmd_list + ["-oN", txt_file, "-oX", xml_file]

    cmd_string = " ".join(full_cmd)
    print(f"\n{Colors.OKBLUE}[+] Executing Command:{Colors.ENDC} {Colors.BOLD}{cmd_string}{Colors.ENDC}")
    print(f"{Colors.OKBLUE}[+] Output Files:{Colors.ENDC}\n    Text: {txt_file}\n    XML:  {xml_file}\n")
    print(f"{Colors.WARNING}Scanning in progress... (Press Ctrl+C to abort){Colors.ENDC}\n")

    try:
        # Execute subprocess streaming output directly to console
        process = subprocess.Popen(
            full_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        if process.stdout:
            for line in process.stdout:
                print(line, end="")

        process.wait()

        if process.returncode == 0:
            print(f"\n{Colors.OKGREEN}[✓] Scan Completed Successfully!{Colors.ENDC}")
            print(f"Results saved to: {txt_file}")
        else:
            print(f"\n{Colors.FAIL}[!] Nmap exited with status code {process.returncode}{Colors.ENDC}")
            print("Note: Certain scan types (-sS, -O) require Administrator or Root privileges.")

    except KeyboardInterrupt:
        print(f"\n{Colors.FAIL}[!] Scan aborted by user (KeyboardInterrupt).{Colors.ENDC}")
    except Exception as e:
        print(f"\n{Colors.FAIL}[!] Execution error: {e}{Colors.ENDC}")


def main() -> None:
    """Main CLI program execution flow."""
    print(DISCLAIMER)

    # Check dependency
    if not check_nmap_installed():
        print(f"{Colors.FAIL}[!] ERROR: Nmap is not installed or not found in system PATH.{Colors.ENDC}")
        print("Please install Nmap from https://nmap.org/download.html and add it to your PATH environment variable.")
        sys.exit(1)

    print(f"{Colors.OKGREEN}[✓] Nmap executable detected successfully.{Colors.ENDC}")
    
    results_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "results"))

    target = ""
    while True:
        try:
            display_menu()
            choice = input(f"\n{Colors.BOLD}Select an option (1-10): {Colors.ENDC}").strip()

            if choice == "10":
                print(f"\n{Colors.OKCYAN}Exiting Nmap Security Auditing Lab CLI. Stay Ethical!{Colors.ENDC}")
                break

            elif choice == "9":
                print(f"\n{Colors.OKBLUE}Current Output Directory:{Colors.ENDC} {results_dir}")
                new_dir = input("Enter new output directory (or press Enter to keep current): ").strip()
                if new_dir:
                    results_dir = os.path.abspath(new_dir)
                    print(f"{Colors.OKGREEN}[✓] Output directory updated to: {results_dir}{Colors.ENDC}")
                continue

            elif choice in [str(i) for i in range(1, 9)]:
                # Prompt target if not already set or ask if user wants to change target
                if not target:
                    raw_target = input(f"{Colors.BOLD}Enter Target IP Address or CIDR (e.g., 192.168.1.100 or scanme.nmap.org): {Colors.ENDC}").strip()
                    if validate_target(raw_target):
                        target = raw_target
                    else:
                        print(f"{Colors.FAIL}[!] Invalid target format. Please enter a valid IP address or CIDR network.{Colors.ENDC}")
                        continue
                else:
                    change_target = input(f"Use existing target '{target}'? (Y/n): ").strip().lower()
                    if change_target == 'n':
                        raw_target = input(f"{Colors.BOLD}Enter New Target IP Address or CIDR: {Colors.ENDC}").strip()
                        if validate_target(raw_target):
                            target = raw_target
                        else:
                            print(f"{Colors.FAIL}[!] Invalid target format.{Colors.ENDC}")
                            continue

                scan_info = get_scan_command(choice, target)
                if scan_info:
                    scan_name, cmd_list = scan_info
                    execute_scan(scan_name, cmd_list, results_dir)

            else:
                print(f"{Colors.FAIL}[!] Invalid selection. Please choose an option between 1 and 10.{Colors.ENDC}")

        except KeyboardInterrupt:
            print(f"\n\n{Colors.OKCYAN}Exiting. Stay Ethical!{Colors.ENDC}")
            break


if __name__ == "__main__":
    main()
