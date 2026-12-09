# Active Directory Policy Manager

This is a reconstructed, runnable version of the Policy Manager code documented
in the Insider Threat Detection Lab report annexure.

## Files

- `policy_manager.py` — interactive menu/controller
- `config.py` — domain name and policy values
- `password_policy.py` — applies password settings through Active Directory
- `lockout_policy.py` — applies account-lockout settings
- `audit_policy.py` — enables selected Windows audit subcategories
- `verify_policy.py` — queries the live domain policy
- `powershell_runner.py` — shared PowerShell execution helper

## Before running

1. Use a Windows Server/domain-controller environment with the ActiveDirectory
   PowerShell module installed.
2. Open an elevated PowerShell or Command Prompt as an account permitted to
   modify domain password policy and audit settings.
3. Edit `config.py`. The domain `curls.local` is copied from the old project
   annexure and is only a recorded example; replace it if your actual AD domain
   differs.
4. Back up/document current domain settings before applying changes.
5. Test in your isolated lab. Applying domain policy changes affects domain
   accounts, not just the machine running the script.

## Run

```powershell
py -m pip install -r requirements.txt
py policy_manager.py
```

Choose `4` first to inspect the current policy. Only choose options 1, 2, or 3
when you intend to change the lab configuration.

## Verify manually

```powershell
Get-ADDefaultDomainPasswordPolicy -Identity "YOUR-DOMAIN"
auditpol /get /category:*
```

## Important implementation notes

- The password and lockout modules use Active Directory cmdlets. They will not
  work on a normal Windows PC without the AD module and suitable domain rights.
- Audit settings are local Windows audit policy settings on the machine where
  `audit_policy.py` runs. Run it on the intended endpoint/domain controller.
- Enabling the global File System audit subcategory alone does not guarantee
  file-access Event 4663. Configure and verify the required SACLs on the target
  files/folders separately.
- The original annexure also discussed RBAC and inactive-account modules, but
  did not include their complete source code. They are intentionally not
  fabricated in this package.
- This package is not a Wazuh integration connector. Wazuh Agent collection
  and event visibility must be configured and tested separately.
