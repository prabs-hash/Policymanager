"""Interactive controller for the Active Directory Policy Manager."""

from password_policy import apply_password_policy
from lockout_policy import apply_lockout_policy
from audit_policy import enable_auditing
from verify_policy import verify


def menu():
    while True:
        print("\n================================")
        print("       AD POLICY MANAGER")
        print("================================")
        print("1. Apply Password Policy")
        print("2. Apply Account Lockout Policy")
        print("3. Enable Security Auditing")
        print("4. Verify Domain Policies")
        print("5. Apply All Policies")
        print("6. Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            apply_password_policy()
        elif choice == "2":
            apply_lockout_policy()
        elif choice == "3":
            enable_auditing()
        elif choice == "4":
            verify()
        elif choice == "5":
            print("\n[*] Applying configured policies...")
            apply_password_policy()
            apply_lockout_policy()
            enable_auditing()
            print("\n[*] Policy operations finished. Run verification separately.")
        elif choice == "6":
            print("Exiting Policy Manager.")
            break
        else:
            print("[-] Invalid option. Choose 1-6.")


if __name__ == "__main__":
    menu()
