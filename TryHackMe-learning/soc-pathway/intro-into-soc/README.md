# Lab: Junior Soc Analyst Intro - TryHackMe.com

## 🎯 Objective
* Identify target IP in SIEM and block IP in firewall 

## 🛠️ Tools & Concepts Used
* **SIEM Dashboard:** Monitoring and filtering critical security alerts.
* **Firewall Management:** Implementing IP blacklists
* **Protocols-used:** SSH (Port 22) brute force

## 🔍 Investigation Steps
1. **Detection:** Observed on-going logs via SIEM to detect any events and the associated IP address.
2. **Triage:** Identified source malicious IP address (`221.181.185.159`). Reverse-searched to find location of IP. 
3. **Containment:** Added the malicious IP to the firewall blocklist to halt active traffic.
4. **Pivoting (independently of actual task):** Noticed a secondary attack vector from a regional IP; noted the need to cross-reference other log types in a live environment.

## 📌 Key Takeaways & IOCs
* **Indicators of Compromise (IOCs):**
  * Malicious IP: `221.181.185.159`
* **Analyst Note:** Escalated the incident to the Shift Lead/Tier 2 per standard pod escalation matrix, keeping local scope clean and documented, also to make sure we are not overloading basic tier attacks to higher tier 3 or higher unecessarily.
