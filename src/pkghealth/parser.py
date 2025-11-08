import sys

def parser(path: str) -> dict:
    """Parse the given file (e.g., requirements.txt) and return its contents as a dictionary."""
    package_dict = {}
    try:
        with open(path, 'r') as file:
            data = file.read()
            for line in data.splitlines():
                if line and not line.startswith('#'):
                    if '==' in line:
                        pkg_name, pkg_version = line.split('==')
                        package_dict[pkg_name.strip()] = pkg_version.strip()
                    else:
                        # Handle packages without explicit version
                        package_dict[line.strip()] = None
        return package_dict
    except FileNotFoundError:
        print(f"File not found at path: {path}")
        sys.exit(1)
