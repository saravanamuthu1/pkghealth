import sys
import subprocess
import json
import urllib.request

def check_package_health(package_dict: dict) -> dict:
    """Check the health of packages — whether they are installed and up to date.

    Args:
        package_dict (dict): Dictionary of package names and versions.

    Returns:
        dict: Dictionary with package name, installed version, latest version, and status.
    """
    health_report = {}

    for pkg, required_version in package_dict.items():
        pkg_info = {
            "installed_version": None,
            "latest_version": None,
            "status": None
        }

        # --- Step 1: Check if package is installed ---
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "show", pkg],
                capture_output=True, text=True
            )

            if result.returncode == 0:
                for line in result.stdout.splitlines():
                    if line.startswith("Version:"):
                        pkg_info["installed_version"] = line.split(":", 1)[1].strip()
                        break
                pkg_info["status"] = "Installed"
            else:
                pkg_info["status"] = "Not Installed"
        except Exception as e:
            pkg_info["status"] = f"Error checking package: {e}"

        # --- Step 2: Check latest version from PyPI ---
        try:
            with urllib.request.urlopen(f"https://pypi.org/pypi/{pkg}/json") as response:
                data = json.load(response)
                latest_version = data["info"]["version"]
                pkg_info["latest_version"] = latest_version
        except Exception:
            pkg_info["latest_version"] = "Unavailable"

        # --- Step 3: Determine overall status ---
        if pkg_info["status"] == "Installed" and pkg_info["installed_version"]:
            if pkg_info["latest_version"] != "Unavailable":
                if pkg_info["installed_version"] == pkg_info["latest_version"]:
                    pkg_info["status"] = "Up-to-date"
                else:
                    pkg_info["status"] = f"Outdated (Latest: {pkg_info['latest_version']})"

        health_report[pkg] = pkg_info

    return health_report

def check_environment_package() -> bool:
    """check if the list of pacakges is installed in the current environment."""
    try:
        result = subprocess.run([
            sys.executable, "-m", "pip", "list"],capture_output=True, text=True)
        print(result.stdout)
        return True
    except Exception as e:
        print(f"Error checking environment packages: {e}")
        return False