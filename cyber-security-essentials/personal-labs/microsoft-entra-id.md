# Enterprise Cloud Identity & Endpoint SOC Lab

## 📌 Project Overview
Built a live Microsoft Entra ID (Azure AD) and Defender XDR environment to simulate, analyze, and triage authentication anomalies and endpoint telemetry as a Tier 1 SOC Analyst.

## 🛠️ Key Skills & Tools Demonstrated
* **Platforms:** Microsoft Entra ID, Azure Portal, Defender XDR
* **SIEM / Logging:** Sign-in Logs (Interactive vs Non-Interactive), Correlation/Request IDs, Resource API logging
* **Concepts:** Conditional Access policy evaluation, MFA Step-Up enforcement, Error Code Triage (50074 vs 50076)

---

## 🔍 Lab 1: Entra ID Authentication & Log Analysis

### 1. Interactive vs Non-Interactive Mechanics
* **Interactive:** User manually supplies credentials/MFA.
* **Non-Interactive:** Background token refreshes from client apps to backend APIs (e.g., Microsoft Graph).

### 2. Triage Scenarios & Error Code Mapping
Documented high-value Entra ID status codes used for credential breach detection:
* **`50076` (Standard App Requirement):** Valid password entered, but the targeted application or standard session required MFA step-up.
* **`50074` (Anomalous / Policy Triggered):** Valid password entered, but a dynamic **Conditional Access or Risk policy** (e.g., VPN shift, untrusted IP, impossible travel) intercepted the login to enforce MFA.

> **SOC Takeaway:** Seeing `50074` or `50076` from an anomalous location confirms **the user's primary password is compromised** even if MFA prevented initial access. Immediate playbook action: Force password reset and revoke refresh tokens.

### 3. Conditional Access Logic & Compliance
* Evaluated Zero-Trust policy structures (`IF condition THEN control`).
* Identified cross-functional value: Using Geoblocking and IP telemetry not only for attack surface reduction but for HR/Legal tax compliance (e.g., tracking unapproved international remote work).
