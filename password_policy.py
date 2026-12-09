"""Apply the configured default domain password policy."""

from config import DOMAIN, PASSWORD_POLICY
from powershell_runner import run_powershell


def apply_password_policy():
    enabled = "$true" if PASSWORD_POLICY["complexity_enabled"] else "$false"
    command = f"""
Import-Module ActiveDirectory -ErrorAction Stop
Set-ADDefaultDomainPasswordPolicy `
    -Identity '{DOMAIN}' `
    -MinPasswordLength {PASSWORD_POLICY["min_password_length"]} `
    -PasswordHistoryCount {PASSWORD_POLICY["password_history"]} `
    -MaxPasswordAge (New-TimeSpan -Days {PASSWORD_POLICY["max_password_age_days"]}) `
    -MinPasswordAge (New-TimeSpan -Days {PASSWORD_POLICY["min_password_age_days"]}) `
    -ComplexityEnabled {enabled} `
    -ErrorAction Stop
Write-Output 'Password policy command completed.'
"""
    try:
        run_powershell(command)
        print("[+] Password policy command completed.")
    except Exception as exc:
        print(f"[-] Password policy failed: {exc}")


if __name__ == "__main__":
    apply_password_policy()
