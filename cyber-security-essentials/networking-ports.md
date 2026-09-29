Main ports to remember

Port 22   - SSH [Secure Shell]          - Secure remote login and command-line connection to an endpoint
Port 23   - Telnet                      - Legacy, unencrypted remote connection (rarely used today, insecure version of port 22)
Port 53   - DNS [Domain Name System]    - Translates domains to IPs via specific resolvers (e.g., Cloudflare/Google)
Port 80   - HTTP                        - Legacy internet protocol, unencrypted plaintext, highly exposed
Port 123  - NTP [Network Time Protocol] - Synchronizes system clocks with trusted time servers
Port 443  - HTTPS [HTTP/1.1, 2, 3]      - Standard modern internet connection - Secured / Encrypted
Port 445  - SMB [Server Message Block]  - File/printer sharing - Common attack vector for lateral movement on local networks
