"""Display the live domain password and lockout policy for verification."""

from config import DOMAIN
from powershell_runner import run_powershell


def verify():
    command = f"""
Import-Module ActiveDirectory -ErrorAction Stop
Get-ADDefaultDomainPasswordPolicy -Identity '{DOMAIN}' |
    Format-List MinPasswordLength, ComplexityEnabled, PasswordHistoryCount,
                MaxPasswordAge, MinPasswordAge, LockoutThreshold,
                LockoutDuration, LockoutObservationWindow
"""
    try:
        run_powershell(command)
    except Exception as exc:
        print(f"[-] Policy verification failed: {exc}")


if __name__ == "__main__":
    verify()
