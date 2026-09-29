# Authentication & Directory Services

Port 88     - Kerberos  - Ticket-based authentication protocol - Used by Active Directory (Vulnerable to Pass-the-Ticket attacks).
Port 389    - LDAP      - Lightweight Directory Access Proto   - Queries directory services (Plaintext by default).
Port 636    - LDAPS     - LDAP Secure                          - Encrypted directory queries via TLS/SSL.
Port 445    - SMB       - Server Message Block                 - Network file and printer sharing (Targeted by malware/EternalBlue).
