# --- main.py ---
import argparse
import sys
from pkghealth.parser import parser
from pkghealth.check import check_package_health

def main():
    # --- Step 1: CLI Argument Parser ---
    parser_cli = argparse.ArgumentParser(
        description="Check health and version status of Python packages from a requirements.txt file."
    )
    parser_cli.add_argument(
        "path",
        type=str,
        help="Path to the requirements.txt file (e.g., ./requirements.txt)"
    )
    args = parser_cli.parse_args()

    # --- Step 2: Parse Packages ---
    print(f"\n🔍 Reading packages from: {args.path}")
    packages = parser(args.path)

    if not packages:
        print("⚠️ No packages found in the provided file.")
        sys.exit(1)

    # --- Step 3: Check Health ---
    report = check_package_health(packages)

    # --- Step 4: Display Results ---
    for pkg, info in report.items():
        print(f"\n📦 {pkg}")
        print(f"  Installed Version : {info['installed_version']}")
        print(f"  Latest Version    : {info['latest_version']}")
        print(f"  Status            : {info['status']}")

if __name__ == "__main__":
    main()
