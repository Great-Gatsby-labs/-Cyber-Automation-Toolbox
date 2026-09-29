#!/usr/bin/env python3
import os

def check_port(port_number):
    """
    Executes a network socket check against a specific target port.
    Utilizes if/else conditioning to prevent script crashes on inactive ports.
    """
    print(f"[*] Analyzing target infrastructure on Port: {port_number}...")
    
    # Netcat execution (nc). Flags: -z (Zero-I/O scanning mode), -w 1 (1-second timeout)
    # The command returns a standard numeric exit status (0 = success/open, >0 = failure/closed)
    status = os.system(f"nc -z -w 1 10.10.10.10 {port_number}")

    # Synchronous decision fork to parse the system response
    if status == 0:
        print(f"[+] NETWORK ALERT: Port {port_number} is ACTIVE and exposed.")
    else:
        print(f"[-] Port {port_number} is inactive. Moving cleanly to next target.")

# AUTOMATION ENGINE: Generates a range sequence from 1 up to (but excluding) 101
common_ports = range(1, 101)

# RESOURCE SHIELD: Pure sequential execution block
# This ensures packet #2 never fires until packet #1 is entirely resolved
for port in common_ports:
    check_port(port)
