
# Active Directory Policy Manager

A Python-based security policy management tool designed to simplify the configuration and verification of Windows Active Directory security policies.

This project is developed as part of an **Insider Threat Detection Lab**, focusing on strengthening domain security through password policies, account lockout mechanisms, Windows security auditing, and policy verification.

## Project Overview

Managing security policies manually in an Active Directory environment can be time-consuming and inconsistent.

The Active Directory Policy Manager provides a centralized, menu-driven interface using Python and PowerShell to configure and verify essential Windows domain security policies.

The main objective is to improve security administration, enforce consistent security configurations, and support security monitoring in an organizational environment.

## Key Features

### 1. Password Policy Management
Configures domain password security requirements.

- Minimum password length
- Password complexity
- Password history
- Maximum password age
- Minimum password age

### 2. Account Lockout Policy
Helps protect domain accounts against password-guessing attempts.

- Failed login attempt threshold
- Account lockout duration
- Lockout observation window

### 3. Windows Security Auditing
Enables security auditing for selected Windows activities.

- Logon events
- Account lockout events
- User account management
- Security group management
- Process creation

These settings help generate security events for monitoring and investigation.

### 4. Policy Verification
Allows administrators to inspect the current Active Directory password and lockout configurations.

It helps compare the configured security policies against the intended settings.

### 5. Wazuh Monitoring Support
The project is designed to work alongside Wazuh.

Windows security events can be collected by the Wazuh Agent and forwarded to the Wazuh Manager for centralized monitoring and analysis.

## Project Architecture

```text
       Administrator
             |
             v
      Policy Manager
          (Python)
             |
      +------+------+
      |      |      |
      v      v      v
   Password Lockout Audit
    Policy  Policy  Policy
      |      |      |
      +------+------+
             |
             v
      Active Directory
             |
             v
     Windows Security Logs
             |
             v
        Wazuh Agent
             |
             v
       Wazuh Manager
             |
             v
       Wazuh Dashboard
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application and automation |
| PowerShell | Active Directory administration |
| Windows Server | Domain environment |
| Active Directory | Identity and policy management |
| Windows Audit Policy | Security event generation |
| Wazuh | Centralized security monitoring |

## Repository Structure

```text
PolicyManager/
│
├── policy_manager.py
├── config.py
├── password_policy.py
├── lockout_policy.py
├── audit_policy.py
├── verify_policy.py
├── powershell_runner.py
├── requirements.txt
└── README.md
```

## Sample Configuration

The following values are examples from the project configuration.

| Security Setting | Configured Value |
|---|---|
| Minimum Password Length | 14 Characters |
| Password History | 24 Passwords |
| Password Complexity | Enabled |
| Maximum Password Age | 90 Days |
| Minimum Password Age | 1 Day |
| Lockout Threshold | 5 Attempts |
| Lockout Duration | 15 Minutes |

Modify these values according to your environment before applying policies.

## Installation and Usage

### Prerequisites

- Windows Server with Active Directory Domain Services.
- Python 3.9 or later.
- PowerShell.
- Active Directory PowerShell module.
- Appropriate administrative permissions.

### Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/PolicyManager.git
```

```bash
cd PolicyManager
```

### Configure the Domain

Open `config.py` and update the domain:

```python
DOMAIN = "your-domain.local"
```

Review the password and lockout settings before execution.

### Run the Application

Open an elevated Command Prompt or PowerShell window:

```powershell
py policy_manager.py
```

### Available Operations

```text
================================
       AD POLICY MANAGER
================================

1. Apply Password Policy
2. Apply Account Lockout Policy
3. Enable Security Auditing
4. Verify Domain Policies
5. Apply All Policies
6. Exit
```

## Project Objectives

- Automate essential Active Directory security configurations.
- Strengthen password and account security.
- Improve Windows security auditing.
- Simplify security policy administration.
- Support centralized security monitoring through Wazuh.
- Establish a foundation for insider-threat monitoring.

## Future Enhancements

- Role-Based Access Control (RBAC) management.
- Automated file and folder permission auditing.
- Advanced policy compliance reporting.
- Integration with additional Wazuh detection rules.
- UEBA-based user activity analysis.
- Automated risk assessment and anomaly detection.

## Security Disclaimer

This project is intended for educational purposes and authorized administration in controlled Windows domain environments.

Always verify configurations and test policy changes in an isolated lab before deploying them in production.

## Author

**Prabu R.**

Cybersecurity | Active Directory Security | Windows Auditing | Wazuh
