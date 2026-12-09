"""Apply the configured domain account-lockout policy."""

from config import DOMAIN, LOCKOUT_POLICY
from powershell_runner import run_powershell


def apply_lockout_policy():
    command = f"""
Import-Module ActiveDirectory -ErrorAction Stop
Set-ADDefaultDomainPasswordPolicy `
    -Identity '{DOMAIN}' `
    -LockoutThreshold {LOCKOUT_POLICY["threshold"]} `
    -LockoutDuration (New-TimeSpan -Minutes {LOCKOUT_POLICY["duration_minutes"]}) `
    -LockoutObservationWindow (New-TimeSpan -Minutes {LOCKOUT_POLICY["observation_minutes"]}) `
    -ErrorAction Stop
Write-Output 'Account lockout policy command completed.'
"""
    try:
        run_powershell(command)
        print("[+] Account lockout policy command completed.")
    except Exception as exc:
        print(f"[-] Account lockout policy failed: {exc}")


if __name__ == "__main__":
    apply_lockout_policy()
