"""Shared configuration for the Active Directory Policy Manager.

IMPORTANT: Set DOMAIN to your actual AD DNS domain before applying policies.
The value below (curls.local) is the value recorded in the original project
annexure; it may not match your current lab.
"""

DOMAIN = "curls.local"

PASSWORD_POLICY = {
    "min_password_length": 14,
    "password_history": 24,
    "max_password_age_days": 90,
    "min_password_age_days": 1,
    "complexity_enabled": True,
}

LOCKOUT_POLICY = {
    "threshold": 5,
    "duration_minutes": 15,
    "observation_minutes": 15,
}

AUDIT_POLICIES = [
    "Logon",
    "Account Lockout",
    "User Account Management",
    "Security Group Management",
    "Process Creation",
]
