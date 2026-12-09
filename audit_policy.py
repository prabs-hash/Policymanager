"""Enable success and failure auditing for selected Windows subcategories."""

import subprocess
from config import AUDIT_POLICIES


def enable_auditing():
    for policy in AUDIT_POLICIES:
        command = [
            "auditpol.exe", "/set",
            f'/subcategory:{policy}',
            "/success:enable",
            "/failure:enable",
        ]
        try:
            result = subprocess.run(
                command, capture_output=True, text=True, check=False
            )
            if result.returncode == 0:
                print(f"[+] Auditing enabled: {policy}")
                if result.stdout.strip():
                    print(result.stdout.strip())
            else:
                print(f"[-] Failed to enable auditing: {policy}")
                if result.stderr.strip():
                    print(result.stderr.strip())
                if result.stdout.strip():
                    print(result.stdout.strip())
        except FileNotFoundError:
            print("[-] auditpol.exe was not found. Run this on Windows.")
            return


if __name__ == "__main__":
    enable_auditing()
