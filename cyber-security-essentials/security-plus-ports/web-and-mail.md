# Web & Network Infrastructure

Port 53     - DNS   - Domain Name System         - Translates domain names to IP addresses (Target for DNS spoofing; secured via DNSSEC).
Ports 67/68 - DHCP  - Dynamic Host Config. Proto - Automatically assigns IP addresses to devices (Vulnerable to rogue DHCP servers).
Port 80     - HTTP  - Hypertext Transfer Proto   - Unencrypted web traffic (Plaintext transmission; vulnerable to packet sniffing).
Port 443    - HTTPS - HTTP Secure                - Encrypted web traffic via TLS/SSL (Gold standard; used by modern apps to traverse firewalls).
Port 123    - NTP   - Network Time Protocol      - Synchronizes system clocks across a network (Critical for log correlation & certificate validation).
