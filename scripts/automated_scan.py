#!/usr/bin/env python3
"""
Nmap Multi-Stage Automated Auditor Script
==========================================
Educational Network Discovery & Security Auditing Suite

Description:
    Executes a structured, multi-stage network security audit on an authorized target:
        Stage 1: Host Discovery & Reachability Check (-sn)
        Stage 2: Fast TCP Port Discovery (-F)
        Stage 3: Comprehensive Service & OS Enumeration (-sV -O)
        Stage 4: Automated NSE Vulnerability Audit (--script vuln)

Usage:
    python automated_scan.py --target 192.168.1.100 [--output-dir ./results] [--timing T3]

Disclaimer:
    This tool is strictly for educational purposes within authorized laboratory
    environments. Network scanning without explicit permission is illegal.
"""

import sys
import os
import shutil
import argparse
import subprocess
import ipaddress
from datetime import datetime
from typing import List, Dict, Any


DISCLAIMER = """
========================================================================
                      EDUCATIONAL LEGAL DISCLAIMER
========================================================================
This tool is strictly intended for educational purposes within a controlled
and authorized lab environment. Perform scans ONLY on systems you own or 
have explicit written authorization to test.
========================================================================
"""


def parse_arguments() -> argparse.Namespace:
    """
    Parses command-line arguments.

    Returns:
        argparse.Namespace: Object containing parsed CLI arguments.
    """
    parser = argparse.ArgumentParser(
        description="Nmap Multi-Stage Automated Security Auditor (Educational Lab Tool)"
    )
    parser.add_argument(
        "-t", "--target",
        required=True,
        help="Target IP address, hostname (e.g., scanme.nmap.org), or CIDR subnet."
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="../results",
        help="Directory to store timestamped scan results (default: ../results)."
    )
    parser.add_argument(
        "--timing",
        choices=["T0", "T1", "T2", "T3", "T4", "T5"],
        default="T3",
        help="Nmap timing template aggressiveness (default: T3)."
    )
    parser.add_argument(
        "--skip-vuln",
        action="store_true",
        help="Skip Stage 4 (NSE Vulnerability Script Audit)."
    )
    return parser.parse_args()


def validate_target(target: str) -> bool:
    """
    Validates IP, CIDR subnet, or standard hostnames.

    Args:
        target (str): Target string to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    target = target.strip()
    if target.lower() in ["localhost", "127.0.0.1", "scanme.nmap.org"]:
        return True

    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        pass

    try:
        ipaddress.ip_network(target, strict=False)
        return True
    except ValueError:
        pass

    return False


def run_stage(stage_num: int, title: str, cmd: List[str], log_prefix: str, output_dir: str) -> bool:
    """
    Executes a single audit stage command using subprocess and logs output.

    Args:
        stage_num (int): Stage sequence number.
        title (str): Descriptive stage title.
        cmd (List[str]): Nmap command array.
        log_prefix (str): File prefix for saved log.
        output_dir (str): Folder path to store scan files.

    Returns:
        bool: True if stage completed with status 0, False otherwise.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    txt_file = os.path.join(output_dir, f"{log_prefix}_{timestamp}.txt")
    xml_file = os.path.join(output_dir, f"{log_prefix}_{timestamp}.xml")

    full_cmd = cmd + ["-oN", txt_file, "-oX", xml_file]
    cmd_str = " ".join(full_cmd)

    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] === STAGE {stage_num}: {title.upper()} ===")
    print(f"[*] Command: {cmd_str}")
    print(f"[*] Saving output to: {txt_file}")

    try:
        process = subprocess.Popen(
            full_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        if process.stdout:
            for line in process.stdout:
                print(f"  | {line}", end="")

        process.wait()

        if process.returncode == 0:
            print(f"[✓] Stage {stage_num} completed successfully.")
            return True
        else:
            print(f"[!] Stage {stage_num} returned non-zero status code: {process.returncode}")
            return False

    except KeyboardInterrupt:
        print(f"\n[!] Stage {stage_num} aborted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] Error executing Stage {stage_num}: {e}")
        return False


def main() -> None:
    """Main execution flow for automated multi-stage network audit."""
    print(DISCLAIMER)

    # Check Nmap installation
    if not shutil.which("nmap"):
        print("[!] ERROR: 'nmap' executable not found in system PATH.")
        sys.exit(1)

    args = parse_arguments()

    if not validate_target(args.target):
        print(f"[!] ERROR: Target '{args.target}' is not a valid IP address, CIDR network, or supported domain.")
        sys.exit(1)

    output_dir = os.path.abspath(args.output_dir)
    os.makedirs(output_dir, exist_ok=True)
    timing_flag = f"-{args.timing}"

    print(f"[*] Starting Automated Network Audit")
    print(f"[*] Target:             {args.target}")
    print(f"[*] Timing Template:    {args.timing}")
    print(f"[*] Output Directory:   {output_dir}")

    # Stage 1: Host Discovery
    cmd_stage1 = ["nmap", "-sn", timing_flag, args.target]
    run_stage(1, "Host Discovery & Ping Audit", cmd_stage1, "stage1_host_discovery", output_dir)

    # Stage 2: Fast Port Scan
    cmd_stage2 = ["nmap", "-F", timing_flag, args.target]
    run_stage(2, "Fast TCP Port Discovery", cmd_stage2, "stage2_fast_ports", output_dir)

    # Stage 3: Service Version & OS Detection
    cmd_stage3 = ["nmap", "-sV", "-O", timing_flag, args.target]
    run_stage(3, "Service Version & OS Enumeration", cmd_stage3, "stage3_services_os", output_dir)

    # Stage 4: NSE Vulnerability Audit
    if not args.skip_vuln:
        cmd_stage4 = ["nmap", "-sV", "--script", "vuln", timing_flag, args.target]
        run_stage(4, "NSE Vulnerability Audit", cmd_stage4, "stage4_vuln_audit", output_dir)
    else:
        print("\n[*] Skipping Stage 4 (NSE Vulnerability Audit) per --skip-vuln flag.")

    print("\n========================================================================")
    print(f"[✓] Automated Security Audit Completed Successfully for target: {args.target}")
    print(f"[✓] Logs saved in: {output_dir}")
    print("========================================================================\n")


if __name__ == "__main__":
    main()
