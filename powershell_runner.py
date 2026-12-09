"""Small helper for running PowerShell commands safely from Python."""

import shutil
import subprocess
import sys


def run_powershell(command: str) -> subprocess.CompletedProcess:
    """Run a PowerShell command and return its completed-process result."""
    executable = shutil.which("powershell.exe") or shutil.which("pwsh")
    if not executable:
        raise RuntimeError(
            "PowerShell was not found. Run this project on the Windows "
            "domain controller or a Windows machine with AD tools installed."
        )

    result = subprocess.run(
        [executable, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
         "-Command", command],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    if result.stdout:
        print(result.stdout.rstrip())
    if result.stderr:
        print(result.stderr.rstrip(), file=sys.stderr)
    if result.returncode != 0:
        raise RuntimeError(f"PowerShell command failed (exit code {result.returncode}).")
    return result
